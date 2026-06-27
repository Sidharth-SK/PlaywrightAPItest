import pytest
from playwright.sync_api import APIRequestContext

from config.settings import AUTH_HEADERS
from data.payloads import create_user_payload

USERS_ENDPOINT = "/public/v2/users"


def test_create_new_user(api_context: APIRequestContext, user_ids: list) -> None:
    payload = create_user_payload()

    response = api_context.post(
        url=USERS_ENDPOINT,
        headers=AUTH_HEADERS,
        data=payload,
    )

    assert response.ok, f"Expected 2xx, got {response.status}"
    assert response.status == 201


    body = response.json()
    print(f"\n[CREATE] Response: {body}")

    assert body["name"] == payload["name"]
    assert body["email"] == payload["email"]
    assert body["gender"] == payload["gender"]
    assert body["status"] == payload["status"]

    user_ids.append(body["id"])


def test_delete_user(api_context: APIRequestContext, user_ids: list) -> None:
    assert user_ids, "No user ID found — did test_create_new_user run first?"

    user_id = user_ids[0]

    response = api_context.delete(
        url=f"{USERS_ENDPOINT}/{user_id}",
        headers=AUTH_HEADERS,
    )

    assert response.ok, f"Expected 2xx, got {response.status}"
    assert response.status == 204
    assert response.status_text == "No Content"

    print(f"\n[DELETE] User {user_id} deleted successfully")