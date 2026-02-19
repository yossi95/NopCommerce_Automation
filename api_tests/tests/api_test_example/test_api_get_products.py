import requests


def test_get_products_returns_list():
    response = requests.get("https://fakestoreapi.com/products")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

def test_get_product_not_found():
    response = requests.get("https://fakestoreapi.com/products/9999")

    assert response.status_code == 404

def test_create_product_missing_title():
    payload = {
        "price": 50,
        "category": "electronics"
    }

    response = requests.post(
        "https://fakestoreapi.com/products",
        json=payload
    )

    print(response.status_code)
    print(response.json())

    assert response.status_code != 200