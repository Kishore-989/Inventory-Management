from rest_framework import serializers
from .models import Category, Product, Order

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    class Meta:
        model = Product
        fields = ["id", "name", "sku", "category", "category_name",
                  "description", "price", "stock_quantity", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    total_price = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    class Meta:
        model = Order
        fields = ["id", "product", "product_name", "quantity", "unit_price",
                  "total_price", "status", "created_at"]
        read_only_fields = ["id", "unit_price", "status", "created_at"]

    def create(self, validated_data):
        try:
            return Order.place(user=self.context["request"].user, **validated_data)
        except ValueError as exc:
            raise serializers.ValidationError({"quantity": str(exc)})
