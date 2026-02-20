from django.db import transaction
from .models import Order, OrderItem
from products.models import Product
from cart.models import Cart

def create_order_from_cart(user):
    """
    Creates an order from the user's cart.
    Deducts stock and clears cart.
    Must be run inside a transaction.atomic() block if caller handles transaction,
    but here we can ensure atomic execution or let caller handle it.
    Recommended to let caller handle atomic for composition with payment.
    """
    cart = Cart.objects.filter(user=user).first()
    if not cart or not cart.items.exists():
        raise ValueError("Cart is empty")

    total_amount = 0
    order = Order.objects.create(user=user, status=Order.Status.PENDING)

    # Fetch cart items
    cart_items = cart.items.select_related('product').all()

    for item in cart_items:
        product = item.product
        quantity = item.quantity

        # LOCK Product
        product_locked = Product.objects.select_for_update().get(id=product.id)

        if product_locked.stock_quantity < quantity:
            raise ValueError(f"Insufficient stock for {product.name}")

        product_locked.stock_quantity -= quantity
        product_locked.save()

        price_at_purchase = product_locked.price
        OrderItem.objects.create(
            order=order,
            product=product_locked,
            quantity=quantity,
            price_at_purchase=price_at_purchase
        )
        total_amount += price_at_purchase * quantity

    order.total_amount = total_amount
    order.save()
    
    # Clear cart
    cart.items.all().delete()
    
    # Trigger Background Task (New!)
    from .tasks import send_order_confirmation_email
    send_order_confirmation_email.delay(order.id)
    
    return order
