import json
import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("data", exist_ok=True)
os.makedirs("charts", exist_ok=True)

def classify_theme(text):
    t = text.lower()
    if any(k in t for k in ["suicidal", "kiharm", "jidhuru", "scars", "sitaki kuishi", "make it all end"]):
        return "Self-harm & suicidal ideation"
    if any(k in t for k in ["violence", "abuser", "kuhepa", "kupiga", "police", "domestic"]):
        return "Domestic & family violence"
    if any(k in t for k in ["poteza", "loss", "grieve", "grief", "shimo kubwa"]):
        return "Grief & bereavement"
    if any(k in t for k in ["trauma", "haunt", "memories", "kitambo", "ptsd"]):
        return "Trauma & PTSD"
    if any(k in t for k in ["hasira", "anger", "kasirika", "gonga", "destroy", "temper"]):
        return "Anger & emotional control"
    if any(k in t for k in ["hopeless", "mzigo", "hakuna hope", "no meaning", "haina maana", "depressed", "depression", "empty", "worthless"]):
        return "Depression & hopelessness"
    return "Stress, anxiety & life pressure"

unique_records = []
seen_pairs = set()

with open("data/training_data.jsonl", "r", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        data = json.loads(line)
        msgs = data["messages"]
        user_text = next((m["content"].strip() for m in msgs if m["role"] == "user"), "")
        assistant_text = next((m["content"].strip() for m in msgs if m["role"] == "assistant"), "")
        
        pair_key = (user_text, assistant_text)
        if pair_key not in seen_pairs:
            seen_pairs.add(pair_key)
            unique_records.append({
                "id": len(unique_records) + 1,
                "theme": classify_theme(user_text),
                "user_prompt": user_text,
                "assistant_response": assistant_text
            })

df = pd.DataFrame(unique_records)
df.to_csv("data/cleaned_sheng_mental_health.csv", index=False)
print(f"Exported {len(df)} unique dialogue pairs to data/cleaned_sheng_mental_health.csv")

counts = df["theme"].value_counts().sort_values()
plt.figure(figsize=(10, 5))
counts.plot(kind="barh", color="#2b6cb0")
plt.title("Distribution of User Distress Themes (n = 198)")
plt.xlabel("Number of Unique Prompts")
plt.tight_layout()
plt.savefig("charts/theme_distribution.png", dpi=300)
print("Saved chart to charts/theme_distribution.png")
