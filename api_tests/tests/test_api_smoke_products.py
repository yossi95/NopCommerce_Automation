

from api_tests.services.products_service import get_all_products


def test_get_products_smoke(api_client):
    response = get_all_products(api_client)

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    # ולידציה בסיסית של אובייקט מוצר
    first = data[0]
    assert "id" in first
    assert "title" in first
    assert "price" in first
