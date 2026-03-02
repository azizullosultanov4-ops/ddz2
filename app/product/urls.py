from django.urls import path
from app.product.views import (
    CategoryAPIView, TypesAPIView, ProductAPIView,
    ProductCreateAPIView,
)

urlpatterns = [
    path("category-list", CategoryAPIView.as_view(), name='category-list'),
    path("type-list", TypesAPIView.as_view(), name='type-list'),
    path("product-list", ProductAPIView.as_view(), name='product-list'),

    path('product-create', ProductCreateAPIView.as_view(), name='create'),
]
