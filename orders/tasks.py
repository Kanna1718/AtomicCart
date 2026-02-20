import time
from celery import shared_task
from django.core.mail import send_mail
from .models import Order

@shared_task
def send_order_confirmation_email(order_id):
    """
    Background task to simulate sending an email after a successful order.
    """
    try:
        order = Order.objects.get(id=order_id)
        # In a real app, you would send an actual email here:
        # send_mail(
        #     'Order Confirmation',
        #     f'Thanks for your purchase! Your order ID is {order.id}',
        #     'from@example.com',
        #     [order.user.email],
        #     fail_silently=False,
        # )
        
        # Simulating work
        print(f"CELERY: Preparing email for Order #{order.id}...")
        time.sleep(2) 
        print(f"CELERY: Email sent successfully to {order.user.email}!")
        
    except Order.DoesNotExist:
        print(f"CELERY ERROR: Order {order_id} not found.")
