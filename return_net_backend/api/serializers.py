from rest_framework import serializers
from .models import Product, ReturnRequest

# Serializer for the Mock Store Products
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

# Serializer for the Return Process (Squad B Logic)
class ReturnRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReturnRequest
        fields = ['id', 'product', 'user_a_location', 'status']