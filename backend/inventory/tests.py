from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Category, Product

class ProductApiTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="tester", password="StrongPass123!")
        self.category = Category.objects.create(name="Stationery")
        self.product = Product.objects.create(
            name="Notebook", sku="NOTE-001", category=self.category,
            price="50.00", stock_quantity=10
        )
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    def test_authenticated_user_can_list_products(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)

    def test_order_reduces_stock(self):
        response = self.client.post("/api/orders/", {
            "product": self.product.id, "quantity": 3
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 7)

    def test_order_rejects_insufficient_stock(self):
        response = self.client.post("/api/orders/", {
            "product": self.product.id, "quantity": 99
        }, format="json")
        self.assertEqual(response.status_code, 400)
