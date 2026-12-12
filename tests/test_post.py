from datetime import datetime, timedelta, timezone

from tests.usercreation import register_and_login, create_post



def test_multiple_topics(client):

    olga = register_and_login(client, "olga")

    post = create_post(client, olga, ["Tech", "Health"])

    assert "Tech" in post["topics"]
    assert "Health" in post["topics"]
    assert len(post["topics"]) == 2


def test_invalid_post(client):

    olga = register_and_login(client, "olga")

    response = client.post(
        "/posts",
        headers=olga,
        json={
            "title": "",
            "body": "Test content",
            "topics": ["Tech"],
            "expires_at": (
                datetime.now(timezone.utc)
                + timedelta(hours=1)
            ).isoformat()
        }
    )
    assert response.status_code == 422

def test_create_d_browse_tech_posts(client):

    olga = register_and_login(client, "olga")
    nick = register_and_login(client, "nick")
    mary = register_and_login(client, "mary")

    create_post(client, olga, ["Tech"])
    create_post(client, nick, ["Tech"])
    create_post(client, mary, ["Tech"])

    response = client.get(
        "/posts?topic=Tech",
        headers=olga
    )

    assert response.status_code == 200

    posts = response.json()

    assert len(posts) == 3

    for post in posts:
        assert "Tech" in post["topics"]
        assert post["like_count"] == 0
        assert post["dislike_count"] == 0
        assert post["comments"] == []
        assert post["status"] == "Live"
        assert post["expires_at"] is not None


def test_health_filter(client):

    nestor = register_and_login(client, "nestor")

    health_post = create_post(client, nestor, ["Health"])

    create_post(client, nestor, ["Tech"])

    response = client.get(
        "/posts?topic=Health",
        headers=nestor
    )

    assert response.status_code == 200

    posts = response.json()

    assert len(posts) == 1
    assert posts[0]["id"] == health_post["id"]



def test_missing_post(client):

    olga = register_and_login(client, "olga")

    response = client.get(
        "/posts/294",
        headers=olga
    )

    assert response.status_code == 404