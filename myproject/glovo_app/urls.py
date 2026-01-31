from django.urls import path, include
from .views import (UserViewSet, CategoryListAPIView,CategoryDetailSerializer, StoreViewSet, ContactViewSet, AddressViewSet, ProductViewSet,
                    OrderViewSet, StoreMenuViewSet, CourierProductViewSet, ReviewViewSet, CategoryDetailAPIView)
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'stores', StoreViewSet)
router.register(r'contact', ContactViewSet)
router.register(r'address', AddressViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'store_menu', StoreMenuViewSet)
router.register(r'courier_products', CourierProductViewSet)
router.register(r'reviews', ReviewViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
]