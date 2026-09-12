from app import app


def test_clear_selections_resets_form_and_diagnosis():
    client = app.test_client()

    response = client.post(
        "/",
        data={"symptoms": ["fever", "cough"], "clear": "true"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"No diagnosis generated yet" in response.data
    assert b"Run Diagnosis" in response.data
