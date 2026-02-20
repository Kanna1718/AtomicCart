from rest_framework import serializers
from .models import Payment
from orders.serializers import OrderSerializer

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'order', 'payment_id', 'payment_method', 'amount', 'status', 'created_at']

class CheckoutSerializer(serializers.Serializer):
    payment_method = serializers.CharField(max_length=50, default="MockGateway")
    # Add card details here if we were doing real payments
