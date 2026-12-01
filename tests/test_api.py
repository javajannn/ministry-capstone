from app.main import app

def test_health():

    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json["status"] == "ok"


def test_valid_renewal():

    client = app.test_client()

    response = client.post(
        "/renewals",
        json={
            "applicant_id": "APP1001",
            "renewal_year": 2027
        }
    )

    assert response.status_code == 202


def test_missing_applicant():

    client = app.test_client()

    response = client.post(
        "/renewals",
        json={
            "renewal_year": 2027
        }
    )

    assert response.status_code == 400


def test_invalid_year():

    client = app.test_client()

    response = client.post(
        "/renewals",
        json={
            "applicant_id": "APP1001",
            "renewal_year": "invalid"
        }
    )

    assert response.status_code == 400
