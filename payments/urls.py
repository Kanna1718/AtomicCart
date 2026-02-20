from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CheckoutView

urlpatterns = [
    path('checkout/', CheckoutView.as_view(), name='checkout'),
]
