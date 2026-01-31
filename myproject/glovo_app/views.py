from .serializers import (UserProfileSerializer,CategoryListSerializer,CategoryDetailSerializer,StoreListSerializer,StoreDetailSerializer,ContactSerializer,AddressSerializer,StoreMenuSerializer,ProductSerializer,OrderSerializer,CourierProductSerializer,ReviewSerializer)

from .models import (UserProfile,Category,Store,Contact,Address,StoreMenu,Product,Order,CourierProduct,Review)
from rest_framework import viewsets,generics

class UserViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer

class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer

class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreListSerializer

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class StoreMenuViewSet(viewsets.ModelViewSet):
    queryset = StoreMenu.objects.all()
    serializer_class = StoreMenuSerializer

class CourierProductViewSet(viewsets.ModelViewSet):
    queryset = CourierProduct.objects.all()
    serializer_class = CourierProductSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
