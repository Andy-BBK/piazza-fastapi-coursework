from datetime import datetime, timedelta, timezone


def register_and_login(client, username):

    email = f"{username}@example.com"

    response = client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": "IloveACC"
        }
    )

    assert response.status_code == 201, response.text

    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "IloveACC"
        }
    )

    assert response.status_code == 200, response.text

    token = response.json()["access_token"]

    assert token

    return {"Authorization": f"Bearer {token}"}

def create_post(client, headers, topics=None, minutes=60):

    if topics is None:
        topics = ["Tech"]

    response = client.post(
        "/posts",
        headers=headers,
        json={
            "title": "Test post",
            "body": "This is a test post",
            "topics": topics,
            "expires_at": (
                datetime.now(timezone.utc)
                + timedelta(minutes=minutes)
            ).isoformat()
        }
    )

    assert response.status_code == 201, response.text

    return response.json()