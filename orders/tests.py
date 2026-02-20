from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from products.models import Product, Category
from cart.models import Cart, CartItem
from orders.models import Order
from payments.models import Payment

User = get_user_model()

class OrderCheckoutTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='buyer@example.com', password='password123')
        self.client.force_authenticate(user=self.user)
        
        self.category = Category.objects.create(name='Gadgets', slug='gadgets')
        self.product = Product.objects.create(
            name='Watch', 
            slug='watch', 
            description='Smart Watch', 
            price=200.00, 
            stock_quantity=5, 
            category=self.category
        )

    def test_add_to_cart_and_checkout(self):
        # 1. Add to Cart
        cart_url = reverse('cart-add-item')
        cart_response = self.client.post(cart_url, {'product_id': self.product.id, 'quantity': 2})
        self.assertEqual(cart_response.status_code, status.HTTP_200_OK)
        
        # 2. Checkout
        checkout_url = reverse('checkout')
        response = self.client.post(checkout_url, {'payment_method': 'Credit Card'})
        
        if response.status_code != status.HTTP_201_CREATED:
            print(f"Checkout Failed: {response.data}")
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(Payment.objects.count(), 1)
        
        order = Order.objects.first()
        self.assertEqual(order.status, Order.Status.PAID)
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.total_amount, 400.00)
        
        # Check Stock Deduction
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 3) # 5 - 2

    def test_checkout_insufficient_stock(self):
        # Add more than stock to cart
        # Actually our cart add logic prevents this, but let's say stock reduced after adding to cart
        
        cart_url = reverse('cart-add-item')
        self.client.post(cart_url, {'product_id': self.product.id, 'quantity': 5})
        
        # Simulate another user buying 1 item
        self.product.stock_quantity = 4
        self.product.save()
        
        # Checkout should fail now
        checkout_url = reverse('checkout')
        response = self.client.post(checkout_url, {'payment_method': 'Credit Card'})
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Order.objects.count(), 0)
        
        # Stock should remain same (4)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 4)
