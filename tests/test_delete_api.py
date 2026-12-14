import requests

def test_delete_existing_post():
    resource_id = 1
    url = f"https://jsonplaceholder.typicode.com/posts/{resource_id}"
    response = requests.delete(url, timeout=10)
    assert response.status_code == 200
    print("Resource ID:", resource_id)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
