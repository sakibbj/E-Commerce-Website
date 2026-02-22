from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import *

class ProductListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'slug', 'image']


class ProductDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'slug', 'image']


class CategoryListSerializers(serializers.ModelSerializer):
    products = ProductListSerializers(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['id', 'name', 'image', 'products']


class CategoryDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'image', 'slug']


class CartItemSerializers(serializers.ModelSerializer):
    product = ProductListSerializers(read_only=True)
    sub_total = serializers.SerializerMethodField()
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'quantity', 'sub_total']

    def get_sub_total(self, cartitem):
        total = cartitem.product.price * cartitem.quantity
        return total
    
class CartSerializers(serializers.ModelSerializer):
    cartitem = CartItemSerializers(read_only=True, many=True)
    cart_total = serializers.SerializerMethodField()
    class Meta:
        model = Cart
        fields = ['id', 'cart_code', 'cartitem', 'cart_total']

    def get_cart_total(self, cart):
        items = cart.cartitem.all()
        total = sum([item.quantity * item.product.price for item in items])
        return total
    

class CartStateSerializers(serializers.ModelSerializer):
    total_quantity = serializers.SerializerMethodField()
    class Meta:
        model = Cart
        fields = ['id', 'cart_code', 'total_quantity']

    def get_total_quantity(self, cart):
        items = cart.cartitem.all()
        total = sum([item.quantity for item in items])
        return total
    

class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ['id', 'first_name', 'last_name', 'profile_pic_url']


class ReviewSerializers(serializers.ModelSerializer):
    user = UserSerializers(read_only=True)
    class Meta:
        model = Review
        fields = ['id', 'user', 'rating', 'review', 'created', 'updated']


class WishlistSerializers(serializers.ModelSerializer):
    user = UserSerializers(read_only=True)
    product = ProductListSerializers(read_only=True)
    class Meta:
        model = Wishlist
        fields = ['id', 'user', 'product', 'created']