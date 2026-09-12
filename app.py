from flask import Flask, render_template, request

from diagnosis_engine import all_symptoms, build_diagnosis_report


app = Flask(__name__, static_folder="templates/static")


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    prevention = None
    score = 0
    selected_symptoms = []
    top_results = []
    diagnosis_report = None

    if request.method == "POST":
        if request.form.get("clear") == "true":
            selected_symptoms = []
            top_results = []
            diagnosis_report = None
            result = None
            prevention = None
            score = 0
        else:
            selected_symptoms = request.form.getlist("symptoms")
            top_results = build_diagnosis_report(selected_symptoms)

            if top_results:
                diagnosis_report = top_results[0]
                result = diagnosis_report["disease"]
                prevention = diagnosis_report["prevention"]
                score = diagnosis_report["score"]

    return render_template(
        "index.html",
        symptoms=all_symptoms,
        result=result,
        prevention=prevention,
        score=score,
        top_results=top_results[:5],
        diagnosis_report=diagnosis_report,
        selected_symptoms=selected_symptoms,
        total_symptoms=len(all_symptoms)
    )


if __name__ == "__main__":
    app.run(debug=True)


