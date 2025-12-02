from django.db import models


class ProductStock(models.Model):
    product_id = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=128)
    quantity_available = models.IntegerField()
    quantity_reserved = models.IntegerField()
    location = models.CharField(max_length=128)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product_stock"
        indexes = [
            models.Index(fields=["product_id"]),
        ]

    def __str__(self):
        return f"{self.product_id} - {self.name}"
