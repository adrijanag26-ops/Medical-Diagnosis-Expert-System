import csv
from pathlib import Path


base_path = Path(__file__).resolve().parent
disease_data = {}

with open(base_path / "diseases.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        disease_data[row["disease_name"]] = row["prevention"]


rules = []

with open(base_path / "rules.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        symptom_list = row["symptoms"].split(",")

        rules.append({
            "disease": row["disease"],
            "symptoms": [symptom.strip().lower() for symptom in symptom_list]
        })


symptom_catalog = set()

with open(base_path / "symptoms.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        symptom_catalog.add(row["symptom_name"].strip().lower())


rule_symptoms = {
    symptom
    for rule in rules
    for symptom in rule["symptoms"]
}

all_symptoms = sorted(symptom_catalog.union(rule_symptoms))


disease_metadata = {
    "Common Cold": {
        "category": "Respiratory Disease Category",
        "specialists": ["General Physician", "ENT Specialist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Flu": {
        "category": "Respiratory Disease Category",
        "specialists": ["General Physician", "Pulmonologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Migraine": {
        "category": "Neurological Disease Category",
        "specialists": ["General Physician", "Neurologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Food Poisoning": {
        "category": "Digestive Disease Category",
        "specialists": ["General Physician", "Gastroenterologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Allergy": {
        "category": "Immune Response Category",
        "specialists": ["General Physician", "Allergist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Dehydration": {
        "category": "Fluid Balance Category",
        "specialists": ["General Physician"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Acidity": {
        "category": "Digestive Disease Category",
        "specialists": ["General Physician", "Gastroenterologist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Viral Fever": {
        "category": "Infectious Disease Category",
        "specialists": ["General Physician"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Sinusitis": {
        "category": "Respiratory Disease Category",
        "specialists": ["General Physician", "ENT Specialist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Conjunctivitis": {
        "category": "Eye Disease Category",
        "specialists": ["General Physician", "Ophthalmologist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Ear Infection": {
        "category": "ENT Disease Category",
        "specialists": ["General Physician", "ENT Specialist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Tonsillitis": {
        "category": "ENT Disease Category",
        "specialists": ["General Physician", "ENT Specialist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Bronchitis": {
        "category": "Respiratory Disease Category",
        "specialists": ["General Physician", "Pulmonologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Heat Exhaustion": {
        "category": "Heat-Related Illness Category",
        "specialists": ["General Physician", "Emergency Physician"],
        "urgency": "High",
        "severity_hint": "Severe"
    },
    "Mild Asthma": {
        "category": "Respiratory Disease Category",
        "specialists": ["General Physician", "Pulmonologist"],
        "urgency": "High",
        "severity_hint": "Severe"
    },
    "Skin Infection": {
        "category": "Skin Disease Category",
        "specialists": ["General Physician", "Dermatologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Motion Sickness": {
        "category": "Balance and Travel Illness Category",
        "specialists": ["General Physician", "ENT Specialist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Constipation": {
        "category": "Digestive Disease Category",
        "specialists": ["General Physician", "Gastroenterologist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Anxiety": {
        "category": "Mental Health Category",
        "specialists": ["General Physician", "Psychiatrist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Insomnia": {
        "category": "Sleep Health Category",
        "specialists": ["General Physician", "Sleep Specialist"],
        "urgency": "Low",
        "severity_hint": "Mild"
    },
    "Mild Anemia": {
        "category": "Blood Health Category",
        "specialists": ["General Physician", "Hematologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "Dental Infection": {
        "category": "Dental Health Category",
        "specialists": ["Dentist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    },
    "UTI": {
        "category": "Urinary Disease Category",
        "specialists": ["General Physician", "Urologist"],
        "urgency": "Moderate",
        "severity_hint": "Moderate"
    }
}


urgent_symptoms = {
    "shortness of breath",
    "rapid heartbeat",
    "chest burning",
    "dizziness",
    "sweating",
    "weakness"
}


def get_disease_metadata(disease):
    return disease_metadata.get(disease, {
        "category": "General Health Category",
        "specialists": ["General Physician"],
        "urgency": "Low",
        "severity_hint": "Mild"
    })


def estimate_severity(disease, confidence, matched_symptoms):
    metadata = get_disease_metadata(disease)

    if any(symptom in urgent_symptoms for symptom in matched_symptoms):
        return "Severe" if confidence >= 80 else "Moderate"

    if confidence >= 85:
        return metadata["severity_hint"]

    if confidence >= 55:
        return "Moderate"

    return "Mild"


def build_diagnosis_report(selected_symptoms):
    ranked_results = []

    for rule in rules:
        matched_symptoms = [
            symptom for symptom in rule["symptoms"]
            if symptom in selected_symptoms
        ]

        if not matched_symptoms:
            continue

        rule_coverage = len(matched_symptoms) / len(rule["symptoms"])
        input_coverage = len(matched_symptoms) / len(selected_symptoms)
        probability = round(((rule_coverage * 0.75) + (input_coverage * 0.25)) * 100)
        metadata = get_disease_metadata(rule["disease"])

        ranked_results.append({
            "disease": rule["disease"],
            "probability": probability,
            "score": len(matched_symptoms),
            "required_symptoms": len(rule["symptoms"]),
            "matched_symptoms": matched_symptoms,
            "category": metadata["category"],
            "specialists": metadata["specialists"],
            "urgency": metadata["urgency"],
            "severity": estimate_severity(
                rule["disease"],
                probability,
                matched_symptoms
            ),
            "prevention": disease_data.get(
                rule["disease"],
                "No preventive documentation available."
            )
        })

    ranked_results.sort(
        key=lambda item: (item["probability"], item["score"]),
        reverse=True
    )

    return ranked_results
