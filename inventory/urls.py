from django.urls import path
from . import views

urlpatterns = [
    path("stock/health/", views.stock_health, name="stock-health"),
    path("stock/<str:product_id>/", views.get_stock, name="stock-detail"),
]
