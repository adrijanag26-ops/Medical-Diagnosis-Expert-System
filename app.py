from flask import Flask, render_template, request
import csv

app = Flask(__name__, static_folder="templates/static")

# --------------------------------
# Load Disease Prevention Data
# --------------------------------

disease_data = {}

with open("diseases.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        disease_data[row["disease_name"]] = row["prevention"]

# --------------------------------
# Load Rules
# --------------------------------

rules = []

with open("rules.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        symptom_list = row["symptoms"].split(",")

        rules.append({
            "disease": row["disease"],
            "symptoms": [s.strip().lower() for s in symptom_list]
        })

# --------------------------------
# Collect All Symptoms
# --------------------------------

all_symptoms = set()

for rule in rules:
    for symptom in rule["symptoms"]:
        all_symptoms.add(symptom)

all_symptoms = sorted(all_symptoms)

# --------------------------------
# Home Route
# --------------------------------

@app.route("/", methods=["GET", "POST"])

def home():

    result = None
    prevention = None
    score = 0
    selected_symptoms = []

    if request.method == "POST":

        selected_symptoms = request.form.getlist("symptoms")

        best_match = None
        highest_score = 0

        for rule in rules:

            match_score = 0

            for symptom in rule["symptoms"]:

                if symptom in selected_symptoms:
                    match_score += 1

            if match_score > highest_score:

                highest_score = match_score
                best_match = rule["disease"]

        if best_match and highest_score > 0:
            result = best_match
            prevention = disease_data.get(best_match, "No preventive documentation available.")
            score = highest_score
        else:
            result = None
            prevention = None
            score = 0

    return render_template(
        "index.html",
        symptoms=all_symptoms,
        result=result,
        prevention=prevention,
        score=score,
        selected_symptoms=selected_symptoms,
        total_symptoms=len(all_symptoms)
    )

# --------------------------------
# Run App
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)