from .models import (UserProfile,Category,Store,Contact,Address,StoreMenu,Product,Order,CourierProduct,Review)

from rest_framework import serializers

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_nane']

class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_nane']

class StoreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['store_name','store_image']

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

class StoreDetailSerializer(serializers.ModelSerializer):
    contacts = serializers.ContactSerializer()
    class Meta:
        model = Store
        fields = ['category','store_name','store_image','contacts','description','owner','created_at']



class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

class StoreMenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreMenu
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class CourierProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourierProduct
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

