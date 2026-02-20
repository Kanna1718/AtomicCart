from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework import permissions

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_root(request, format=None):
    return Response({
        'auth-register': reverse('register', request=request, format=format),
        'auth-login': reverse('token_obtain_pair', request=request, format=format),
        'products': reverse('product-list', request=request, format=format),
        'categories': reverse('category-list', request=request, format=format),
        'cart': reverse('cart-list', request=request, format=format),
        'orders': reverse('orders-list', request=request, format=format),
        'checkout': reverse('checkout', request=request, format=format),
        'swagger-docs': reverse('swagger-ui', request=request, format=format),
        'redoc-docs': reverse('redoc', request=request, format=format),
        'schema': reverse('schema', request=request, format=format),
    })
