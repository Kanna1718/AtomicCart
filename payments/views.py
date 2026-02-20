from rest_framework import views, status, permissions
from rest_framework.response import Response
from django.db import transaction
import uuid

from .models import Payment
from .serializers import CheckoutSerializer, PaymentSerializer
from orders.services import create_order_from_cart
from orders.models import Order
from orders.serializers import OrderSerializer

from drf_spectacular.utils import extend_schema
from .serializers import CheckoutSerializer, PaymentSerializer

class CheckoutView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    @extend_schema(
        request=CheckoutSerializer,
        responses={201: OrderSerializer},
    )
    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        payment_method = serializer.validated_data['payment_method']
        
        try:
            with transaction.atomic():
                # 1. Create Order (Stock deduction happens here)
                order = create_order_from_cart(request.user)
                
                # 2. Simulate Payment Gateway Call
                # In real world, we'd call Stripe/Razorpay here
                payment_success = self.mock_payment_gateway(order.total_amount)
                
                if not payment_success:
                    raise Exception("Payment declined by gateway")
                
                # 3. Create Payment Record
                payment = Payment.objects.create(
                    order=order,
                    payment_id=f"PAY-{uuid.uuid4().hex[:12].upper()}",
                    payment_method=payment_method,
                    amount=order.total_amount,
                    status=Payment.Status.SUCCESS
                )
                
                # 4. Update Order Status
                order.status = Order.Status.PAID
                order.save()
                
                return Response({
                    "message": "Checkout successful",
                    "order": OrderSerializer(order).data,
                    "payment_id": payment.payment_id
                }, status=status.HTTP_201_CREATED)

        except ValueError as e:
            # Stock or Cart errors
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            # Payment or System errors
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def mock_payment_gateway(self, amount):
        # Function to simulate payment success/failure
        # For now, always success. Can add random logic or flags.
        return True
