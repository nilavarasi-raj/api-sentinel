import requests
import pytest
def test_partial_update_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    payload = {
        "title": "Updated using PATCH"
    }
    response = requests.patch(url, json=payload, timeout=10)
    assert response.status_code == 200

    response_data = response.json()
    print("Status Code:", response.status_code)
    print("Request Payload:", payload)
    print("Response Body:", response_data)

def test_validate_patch_updated_value():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    payload = {
        "title": "Updated using PATCH"
    }
    response = requests.patch(url, json=payload, timeout=10)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["title"] == payload["title"]

    print("Expected Title:", payload["title"])
    print("Actual Title:", response_data["title"])
    print("PATCH updated field validated successfully")

def test_validate_patch_unchanged_fields():

    url = "https://jsonplaceholder.typicode.com/posts/1"
    #Retrieve original data
    get_response = requests.get(url, timeout=10)
    assert get_response.status_code == 200
    original_data = get_response.json()

    #Update title using PATCH
    payload = {
        "title": "Updated using PATCH"
    }
    patch_response = requests.patch(url, json=payload, timeout=10)
    assert patch_response.status_code == 200
    updated_data = patch_response.json()

    #Validate updated field
    assert updated_data["title"] == payload["title"]

    #Validate unchanged fields
    assert updated_data["id"] == original_data["id"]
    assert updated_data["userId"] == original_data["userId"]
    assert updated_data["body"] == original_data["body"]

    print("Title updated successfully")
    print("ID remains unchanged")
    print("User ID remains unchanged")
    print("Body remains unchanged")
    print("All unchanged fields validated successfully")


@pytest.mark.xfail(
    reason="Demo API returns 200 for nonexistent PATCH resource; expected 404 is not supported by observed behaviour",
    strict=True
)
def test_patch_nonexistent_post():

    resource_id = 99999

    url = f"https://jsonplaceholder.typicode.com/posts/{resource_id}"

    payload = {
        "title": "Invalid PATCH Update"
    }

    response = requests.patch(url, json=payload, timeout=10)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 404
