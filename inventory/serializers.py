from rest_framework import serializers
from .models import ProductStock


class ProductStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductStock
        fields = [
            "product_id",
            "name",
            "quantity_available",
            "quantity_reserved",
            "location",
            "updated_at",
        ]
