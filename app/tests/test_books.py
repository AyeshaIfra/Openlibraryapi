from fastapi.testclient import TestClient

from app.main import app


client = TestClient(
    app
)


def test_invalid_isbn():

    response = client.post(
        "/books",
        json={
            "isbn": "abc"
        }
    )

    assert (
        response.status_code
        == 422
    )


def test_missing_isbn():

    response = client.post(
        "/books",
        json={}
    )

    assert (
        response.status_code
        == 422
    )


def test_valid_isbn():

    response = client.post(
        "/books",
        json={
            "isbn":
            "9780140328721"
        }
    )

    assert (
        response.status_code
        in [201, 409]
    )