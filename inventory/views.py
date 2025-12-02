from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import ProductStock
from .serializers import ProductStockSerializer


@api_view(["GET"])
def stock_health(request):
    return Response({"status": "ok", "service": "ms2-stock"}, status=status.HTTP_200_OK)


@api_view(["GET"])
def get_stock(request, product_id: str):
    """
    Devuelve el estado de stock de un producto.
    Este endpoint es el que usará MS1 para el experimento de latencia.
    """
    try:
        product = ProductStock.objects.get(product_id=product_id)
    except ProductStock.DoesNotExist:
        return Response(
            {"detail": f"Product with id {product_id} not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    serializer = ProductStockSerializer(product)
    return Response(serializer.data, status=status.HTTP_200_OK)
