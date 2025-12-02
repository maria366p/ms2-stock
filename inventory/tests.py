from django.test import TestCase
from django.urls import reverse
from .models import ProductStock


class StockAPITest(TestCase):
    def setUp(self):
        ProductStock.objects.create(
            product_id="P001",
            name="Producto Demo",
            quantity_available=100,
            quantity_reserved=10,
            location="Bodega Central",
        )

    def test_get_existing_stock(self):
        url = "/stock/P001/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["product_id"], "P001")

    def test_get_nonexistent_stock(self):
        url = "/stock/NOEXISTE/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
