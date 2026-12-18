
import json
import re
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. Set project directories
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "training_data.jsonl"
DATA_DIR = PROJECT_ROOT / "data"
CHART_DIR = PROJECT_ROOT / "charts"

DATA_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. Define thematic keywords
# --------------------------------------------------

THEME_KEYWORDS = {
    "Self-harm and suicidal ideation": [
        "suicide", "suicidal", "kill myself", "end my life",
        "self harm", "self-harm"
    ],
    "Domestic and family violence": [
        "domestic violence", "abuse", "abusive",
        "beating", "hit me", "violence"
    ],
    "Grief and bereavement": [
        "death", "died", "passed away", "funeral",
        "grief", "mourning", "lost someone"
    ],
    "Trauma-related expressions": [
        "trauma", "traumatic", "flashback",
        "nightmare", "harassment", "assault"
    ],
    "Anger and emotional control": [
        "anger", "angry", "rage", "irritated",
        "temper", "control my emotions"
    ],
    "Depression and hopelessness": [
        "depressed", "depression", "hopeless",
        "worthless", "empty", "no motivation"
    ],
    "Stress and anxiety": [
        "stress", "stressed", "anxiety", "anxious",
        "worry", "worried", "panic", "overwhelmed"
    ],
}


# --------------------------------------------------
# 3. Text cleaning and classification
# --------------------------------------------------

def clean_text(text):
    """Normalize text for consistent keyword matching."""
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def classify_theme(text):
    """
    Assign one primary theme using predefined keywords.
    Unmatched prompts are retained as unclassified.
    """
    normalized_text = clean_text(text)

    for theme, keywords in THEME_KEYWORDS.items():
        for keyword in keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, normalized_text):
                return theme

    return "Other / Unclassified"


# --------------------------------------------------
# 4. Extract the first user and assistant messages
# --------------------------------------------------

def extract_first_exchange(record):
    """Extract the first user message and first assistant reply."""

    messages = record.get("messages", [])

    if not isinstance(messages, list):
        return None, None

    user_message = None
    assistant_message = None

    for message in messages:
        if not isinstance(message, dict):
            continue

        role = message.get("role")
        content = message.get("content")

        if not isinstance(content, str):
            continue

        if role == "user" and user_message is None:
            user_message = content

        elif role == "assistant" and user_message is not None:
            assistant_message = content
            break

    return user_message, assistant_message


# --------------------------------------------------
# 5. Read the JSONL dataset
# --------------------------------------------------

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}\n"
        "Check that training_data.jsonl is in the project root."
    )

records = []

with INPUT_FILE.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):

        if not line.strip():
            continue

        try:
            record = json.loads(line)

        except json.JSONDecodeError:
            print(f"Skipping invalid JSON at line {line_number}")
            continue

        user_text, assistant_text = extract_first_exchange(record)

        if not user_text or not assistant_text:
            continue

        records.append({
            "user_prompt": user_text.strip(),
            "assistant_response": assistant_text.strip()
        })


# --------------------------------------------------
# 6. Create and clean the DataFrame
# --------------------------------------------------

df = pd.DataFrame(records)

if df.empty:
    raise ValueError(
        "No valid user-assistant exchanges were extracted. "
        "Check the JSONL message structure."
    )

initial_count = len(df)

df = df.drop_duplicates(
    subset=["user_prompt", "assistant_response"]
).reset_index(drop=True)

print(f"Extracted exchanges: {initial_count}")
print(f"Unique exchanges: {len(df)}")
print(f"Duplicate exchanges removed: {initial_count - len(df)}")


# --------------------------------------------------
# 7. Assign primary themes
# --------------------------------------------------

df["theme"] = df["user_prompt"].apply(classify_theme)


# --------------------------------------------------
# 8. Calculate theme frequencies and percentages
# --------------------------------------------------

theme_summary = (
    df["theme"]
    .value_counts()
    .rename_axis("theme")
    .reset_index(name="count")
)

theme_summary["percentage"] = (
    theme_summary["count"] / len(df) * 100
).round(2)

theme_summary = theme_summary.sort_values(
    by="count",
    ascending=False
)


# --------------------------------------------------
# 9. Save analysis files
# --------------------------------------------------

cleaned_file = DATA_DIR / "cleaned_sheng_mental_health.csv"
summary_file = DATA_DIR / "theme_summary.csv"

df.to_csv(cleaned_file, index=False, encoding="utf-8")
theme_summary.to_csv(summary_file, index=False, encoding="utf-8")


# --------------------------------------------------
# 10. Create theme distribution chart
# --------------------------------------------------

plot_data = theme_summary.sort_values(
    by="count",
    ascending=True
)

plt.figure(figsize=(10, 6))

plt.barh(
    plot_data["theme"],
    plot_data["count"]
)

plt.xlabel("Number of conversations")
plt.ylabel("Primary theme")
plt.title(
    f"Distribution of Primary Themes "
    f"(n = {len(df)})"
)

plt.tight_layout()

chart_file = CHART_DIR / "theme_distribution.png"

plt.savefig(chart_file, dpi=300, bbox_inches="tight")
plt.close()


# --------------------------------------------------
# 11. Print results
# --------------------------------------------------

print("\nTHEME DISTRIBUTION")
print(theme_summary.to_string(index=False))

print("\nAnalysis completed.")
print(f"Cleaned data: {cleaned_file}")
print(f"Theme summary: {summary_file}")
print(f"Chart: {chart_file}")

print(
    "\nMethod note: Each unique first user-assistant exchange "
    "receives one primary theme based on keyword matching. "
    "This is an exploratory rule-based classification, "
    "not a clinically validated assessment."
)
