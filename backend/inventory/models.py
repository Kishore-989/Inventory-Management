from django.conf import settings
from django.db import models, transaction
from django.core.validators import MinValueValidator

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=160)
    sku = models.CharField(max_length=50, unique=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    stock_quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.name} ({self.sku})"

class Order(models.Model):
    STATUS_CHOICES = [("PLACED", "Placed"), ("CANCELLED", "Cancelled")]
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="orders")
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PLACED")
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return self.quantity * self.unit_price

    @classmethod
    def place(cls, *, product, quantity, user):
        with transaction.atomic():
            locked = Product.objects.select_for_update().get(pk=product.pk)
            if quantity < 1:
                raise ValueError("Quantity must be at least 1.")
            if locked.stock_quantity < quantity:
                raise ValueError("Insufficient stock.")
            locked.stock_quantity -= quantity
            locked.save(update_fields=["stock_quantity", "updated_at"])
            return cls.objects.create(
                product=locked, quantity=quantity,
                unit_price=locked.price, created_by=user
            )
 