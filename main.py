from diagnosis_engine import all_symptoms, build_diagnosis_report


def format_symptom(symptom):
    return symptom.title()


print("\n===== MEDICAL DIAGNOSIS EXPERT SYSTEM =====\n")

print("Available Symptoms:\n")

for symptom in all_symptoms:
    print("-", format_symptom(symptom))

user_input = input(
    "\nEnter symptoms separated by commas:\n"
)

user_symptoms = [
    symptom.strip().lower()
    for symptom in user_input.split(",")
    if symptom.strip()
]

diagnosis_results = build_diagnosis_report(user_symptoms)

if diagnosis_results:
    best_result = diagnosis_results[0]

    print("\n===== HYBRID DIAGNOSIS RESULT =====")
    print(f"\nRule Engine Category: {best_result['category']}")
    print(
        "\nML Prediction Estimate: "
        f"{best_result['disease']} ({best_result['probability']}%)"
    )
    print(
        "\nFinal Diagnosis: "
        f"{best_result['disease']} "
        f"({best_result['probability']}% Confidence)"
    )
    print(
        "\nMatched Symptoms Score: "
        f"{best_result['score']} of {best_result['required_symptoms']}"
    )

    print("\nDisease Severity Assessment:")
    print(f"- Severity: {best_result['severity']}")
    print(f"- Urgency Level: {best_result['urgency']}")

    print("\nMulti-Disease Risk Scoring:")
    for result in diagnosis_results[:5]:
        print(f"- {result['disease']}: {result['probability']}%")

    print("\nHealthcare Recommendation Module:")
    print("- Suggested Specialist:")
    for specialist in best_result["specialists"]:
        print(f"  - {specialist}")
    print("- Visit a nearby clinic or hospital if symptoms persist or worsen.")

    print(
        "\nPrevention Advice: "
        f"{best_result['prevention']}"
    )
else:
    print("\nNo disease matched.")
    print("Please consult a doctor.")

print("\n================================")
