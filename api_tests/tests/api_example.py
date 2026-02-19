import requests

payload = {
    "title": "Test Product",
    "price": 99.9,
    "description": "QA test product",
    "image": "https://i.pravatar.cc",
    "category": "electronics"
}

response = requests.post(
    "https://fakestoreapi.com/products",
    json=payload
)

print(response.status_code)
print(response.json())
