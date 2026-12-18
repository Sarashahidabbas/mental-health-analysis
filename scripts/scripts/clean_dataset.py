
import json
import re
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "training_data.jsonl"
OUTPUT_DIR = PROJECT_ROOT / "data"
CHART_DIR = PROJECT_ROOT / "charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cleaned_sheng_mental_health.csv"
SUMMARY_FILE = OUTPUT_DIR / "theme_summary.csv"
CHART_FILE = CHART_DIR / "theme_distribution.png"


# --------------------------------------------------
# 2. TEXT CLASSIFICATION
# --------------------------------------------------

THEME_KEYWORDS = {
    "Self-harm and suicidal ideation": [
        "suicidal",
        "suicide",
        "self-harm",
        "self harm",
        "kiharm",
        "jidhuru",
        "sitaki kuishi",
        "make it all end",
        "sitaki kuendelea kuishi"
    ],

    "Domestic and family violence": [
        "domestic violence",
        "family violence",
        "abuse",
        "abuser",
        "violence",
        "kupiga",
        "kuumizwa",
        "gbv"
    ],

    "Grief and bereavement": [
        "grief",
        "grieve",
        "bereavement",
        "loss",
        "nimepoteza",
        "poteza",
        "shimo kubwa"
    ],

    "Trauma-related expressions": [
        "trauma",
        "traumatic",
        "ptsd",
        "haunt",
        "memories",
        "kitambo"
    ],

    "Anger and emotional control": [
        "anger",
        "angry",
        "hasira",
        "kasirika",
        "temper",
        "frustrated"
    ],

    "Depression and hopelessness": [
        "depressed",
        "depression",
        "hopeless",
        "hopelessness",
        "worthless",
        "mzigo",
        "haina maana",
        "hakuna hope",
        "empty",
        "no meaning",
        "sad"
    ],

    "Stress and anxiety": [
        "stress",
        "anxiety",
        "anxious",
        "worry",
        "worried",
        "overwhelmed",
        "pressure",
        "panic",
        "fear",
        "burnout"
    ]
}


def normalize_text(text):
    """Normalize text for exploratory keyword matching."""

    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def classify_theme(text):
    """
    Assign one exploratory primary theme.

    Classification is based on predefined keywords.
    Unmatched prompts are retained as Other / Unclassified.
    """

    normalized = normalize_text(text)

    for theme, keywords in THEME_KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            return theme

    return "Other / Unclassified"


# --------------------------------------------------
# 3. EXTRACT CONVERSATIONAL RECORDS
# --------------------------------------------------

def extract_first_exchange(record):
    """
    Extract the first user prompt and first assistant response.

    The current analysis treats one extracted exchange
    as the analytical unit.
    """

    messages = record.get("messages", [])

    user_text = ""
    assistant_text = ""

    for message in messages:

        role = message.get("role")
        content = message.get("content", "")

        if not isinstance(content, str):
            continue

        content = content.strip()

        if role == "user" and not user_text:
            user_text = content

        elif role == "assistant" and not assistant_text:
            assistant_text = content

        if user_text and assistant_text:
            break

    return user_text, assistant_text


def load_dataset(file_path):
    """Load JSONL records and extract user-assistant exchanges."""

    records = []
    seen_pairs = set()

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                record = json.loads(line)

            except json.JSONDecodeError:
                print(
                    f"Skipping invalid JSON at line {line_number}"
                )
                continue

            user_text, assistant_text = extract_first_exchange(record)

            if not user_text or not assistant_text:
                continue

            pair_key = (user_text, assistant_text)

            if pair_key in seen_pairs:
                continue

            seen_pairs.add(pair_key)

            records.append({
                "user_prompt": user_text,
                "assistant_response": assistant_text
            })

    return records


# --------------------------------------------------
# 4. CREATE CLEANED DATASET
# --------------------------------------------------

records = load_dataset(INPUT_FILE)

if not records:
    raise ValueError(
        "No valid user-assistant dialogue pairs were found."
    )

df = pd.DataFrame(records)

df.insert(
    0,
    "id",
    range(1, len(df) + 1)
)

df["theme"] = df["user_prompt"].apply(classify_theme)

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print("\nDATA PREPROCESSING COMPLETE")
print("--------------------------------")
print(f"Unique dialogue pairs: {len(df)}")
print(f"Output file: {OUTPUT_FILE}")


# --------------------------------------------------
# 5. THEMATIC FREQUENCY ANALYSIS
# --------------------------------------------------

theme_summary = (
    df["theme"]
    .value_counts()
    .rename_axis("theme")
    .reset_index(name="frequency")
)

theme_summary["percentage"] = (
    theme_summary["frequency"] / len(df) * 100
).round(2)

theme_summary.to_csv(
    SUMMARY_FILE,
    index=False,
    encoding="utf-8"
)

print("\nTHEMATIC DISTRIBUTION")
print("--------------------------------")
print(theme_summary.to_string(index=False))


# --------------------------------------------------
# 6. VISUALIZATION
# --------------------------------------------------

plot_data = theme_summary.sort_values(
    by="frequency",
    ascending=True
)

plt.figure(figsize=(11, 6))

plt.barh(
    plot_data["theme"],
    plot_data["frequency"]
)

plt.title(
    f"Exploratory Distribution of Mental Health Themes "
    f"(n = {len(df)})"
)

plt.xlabel("Number of Unique Dialogue Pairs")
plt.ylabel("Exploratory Theme")

plt.tight_layout()

plt.savefig(
    CHART_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"\nChart saved to: {CHART_FILE}")


# --------------------------------------------------
# 7. ANALYSIS NOTES
# --------------------------------------------------

print("\nMETHODOLOGICAL NOTES")
print("--------------------------------")
print("1. Classification uses predefined keywords.")
print("2. Each dialogue pair receives one primary theme.")
print("3. Unmatched prompts are classified as Other / Unclassified.")
print("4. The first user prompt and first assistant response are extracted.")
print("5. Assistant response categories are not automatically validated.")
print("6. Frequencies describe this dataset, not population prevalence.")
