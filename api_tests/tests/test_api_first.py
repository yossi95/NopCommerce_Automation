
import requests


def test_simple_api_call():
    response = requests.get("https://fakestoreapi.com/products")

    data = response.json()

    print(type(data))
    print(len(data))

    assert response.status_code == 200
