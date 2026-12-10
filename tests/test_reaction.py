from tests.usercreation import register_and_login, create_post

def test_like(client):

    olga = register_and_login(client, "olga")
    nick = register_and_login(client, "nick")

    post = create_post(client, olga, ["Health"])

    response = client.put(
        f"/posts/{post['id']}/reaction",
        headers=nick,
        json={"value": "like"}
    )

    assert response.status_code == 200, response.text
    assert response.json()["like_count"] == 1
    assert response.json()["dislike_count"] == 0

def test_dislike(client):

    olga = register_and_login(client, "olga")
    nick = register_and_login(client, "nick")

    post = create_post(client, olga, ["Tech"])

    response = client.put(
        f"/posts/{post['id']}/reaction",
        headers=nick,
        json={"value": "dislike"}
    )

    assert response.status_code == 200, response.text
    assert response.json()["like_count"] == 0
    assert response.json()["dislike_count"] == 1


def test_own_post_reaction(client):

    mary = register_and_login(client, "mary")

    post = create_post(client, mary, ["Politics"])

    response = client.put(
        f"/posts/{post['id']}/reaction",
        headers=mary,
        json={"value": "like"}
    )

    assert response.status_code == 403, response.text
