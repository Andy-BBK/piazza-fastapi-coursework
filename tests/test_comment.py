from tests.usercreation import register_and_login, create_post


def test_add_comment(client):

    olga = register_and_login(client, "olga")
    nick = register_and_login(client, "nick")

    post = create_post(client, olga, ["Tech"])

    response = client.post(
        f"/posts/{post['id']}/comments",
        headers=nick,
        json={"body": "This is my comment"}
    )

    assert response.status_code == 201, response.text
    assert response.json()["body"] == "This is my comment"
    assert response.json()["post_id"] == post["id"]

def test_multiple_comments(client):

    olga = register_and_login(client, "olga")
    nick = register_and_login(client, "nick")

    post = create_post(client, olga, ["Tech"])

    first = client.post(
        f"/posts/{post['id']}/comments",
        headers=nick,
        json={"body": "Comment 1"}
    )

    second = client.post(
        f"/posts/{post['id']}/comments",
        headers=nick,
        json={"body": "Comment 2"}
    )

    assert first.status_code == 201, first.text
    assert second.status_code == 201, second.text


def test_empty_comment(client):

    olga = register_and_login(client, "olga")

    post = create_post(client, olga, ["Tech"])

    response = client.post(
        f"/posts/{post['id']}/comments",
        headers=olga,
        json={"body": "   "}
    )

    assert response.status_code == 422, response.text