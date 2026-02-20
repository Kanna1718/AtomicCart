from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from products.models import Product, Category

User = get_user_model()

class ProductTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(email='admin@example.com', password='password123')
        self.customer = User.objects.create_user(email='customer@example.com', password='password123')
        
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            name='Laptop', 
            slug='laptop', 
            description='A good laptop', 
            price=1000.00, 
            stock_quantity=10, 
            category=self.category
        )

    def test_get_products_list(self):
        url = reverse('product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Using configured pagination logic, results are in 'results' or direct list (default limit/offset in settings puts details in results)
        if 'results' in response.data:
            self.assertEqual(len(response.data['results']), 1)
        else:
             self.assertEqual(len(response.data), 1)

    def test_create_product_admin(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse('product-list')
        data = {
            'name': 'Phone', 
            'slug': 'phone', 
            'description': 'Smartphone', 
            'price': 500.00, 
            'stock_quantity': 20, 
            'category_id': self.category.id
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)

    def test_create_product_customer_forbidden(self):
        self.client.force_authenticate(user=self.customer)
        url = reverse('product-list')
        data = {
            'name': 'Tablet', 
            'slug': 'tablet', 
            'price': 300.00, 
            'stock_quantity': 5, 
            'category_id': self.category.id
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
