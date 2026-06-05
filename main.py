import csv

# -----------------------------
# Load Diseases and Prevention
# -----------------------------

disease_data = {}

with open("diseases.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        disease_data[row["disease_name"]] = row["prevention"]

# -----------------------------
# Load Rules
# -----------------------------

rules = []

with open("rules.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        symptom_list = row["symptoms"].split(",")

        rules.append({
            "disease": row["disease"],
            "symptoms": [s.strip().lower() for s in symptom_list]
        })

# -----------------------------
# Display Symptoms
# -----------------------------

all_symptoms = set()

for rule in rules:
    for symptom in rule["symptoms"]:
        all_symptoms.add(symptom)

print("\n===== MEDICAL DIAGNOSIS EXPERT SYSTEM =====\n")

print("Available Symptoms:\n")

for symptom in sorted(all_symptoms):
    print("-", symptom.title())

# -----------------------------
# User Input
# -----------------------------

user_input = input(
    "\nEnter symptoms separated by commas:\n"
)

user_symptoms = [
    s.strip().lower()
    for s in user_input.split(",")
]

# -----------------------------
# Diagnosis Logic
# -----------------------------

best_match = None
highest_score = 0

for rule in rules:

    match_score = 0

    for symptom in rule["symptoms"]:
        if symptom in user_symptoms:
            match_score += 1

    if match_score > highest_score:
        highest_score = match_score
        best_match = rule["disease"]

# -----------------------------
# Output Result
# -----------------------------

if best_match and highest_score > 0:

    print("\n===== DIAGNOSIS RESULT =====")

    print(f"\nPossible Disease: {best_match}")

    print(
        f"\nMatched Symptoms Score: "
        f"{highest_score}"
    )

    print(
        f"\nPrevention Advice: "
        f"{disease_data[best_match]}"
    )

else:

    print("\nNo disease matched.")
    print("Please consult a doctor.")

print("\n================================")