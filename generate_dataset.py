import pandas as pd
import random
import os

os.makedirs("dataset", exist_ok=True)

# -------- SYMPTOMS --------
symptoms = [
"fever","cough","fatigue","body_pain","chills",
"nausea","vomiting","diarrhea","abdominal_pain",
"headache","dizziness","blurred_vision",
"chest_pain","shortness_of_breath","palpitations",
"joint_pain","back_pain","swelling",
"skin_rash","itching",
"burning_urination","frequent_urination",
"weight_loss","weight_gain","loss_of_appetite",

# Gyne
"irregular_periods","missed_periods","pelvic_pain",
"vaginal_discharge","breast_tenderness","heavy_bleeding"
]

# -------- DISEASE LOGIC --------
disease_rules = {

# General
"Flu": ["fever","cough","fatigue","body_pain"],
"Common Cold": ["cough","fever"],
"Dengue": ["fever","body_pain","chills"],
"Food Poisoning": ["vomiting","diarrhea","abdominal_pain"],
"Typhoid": ["fever","loss_of_appetite","fatigue"],

# Neuro
"Migraine": ["headache","dizziness","nausea"],

# Cardio
"Heart Disease": ["chest_pain","shortness_of_breath","palpitations"],

# Skin
"Skin Allergy": ["skin_rash","itching"],

# Urinary
"UTI": ["burning_urination","frequent_urination"],

# Gyne
"PCOS": ["irregular_periods","weight_gain"],
"PCOD": ["irregular_periods","pelvic_pain"],
"Pregnancy": ["missed_periods","nausea","breast_tenderness"],
"Menorrhagia": ["heavy_bleeding"],
"Vaginitis": ["vaginal_discharge","itching"]
}

rows = []

# -------- DATA GENERATION --------
for disease, main_symptoms in disease_rules.items():

    for _ in range(120):  # rows per disease

        row = [0]*len(symptoms)

        # Set important symptoms = 1
        for s in main_symptoms:
            if s in symptoms:
                row[symptoms.index(s)] = 1

        # Add small noise (realistic variation)
        for i in range(len(symptoms)):
            if random.random() < 0.05:
                row[i] = 1

        rows.append(row + [disease])

# -------- CREATE DATAFRAME --------
df = pd.DataFrame(rows, columns=symptoms + ["disease"])

df.to_csv("dataset/symptoms_dataset.csv", index=False)

print("✅ Smart dataset created successfully!")