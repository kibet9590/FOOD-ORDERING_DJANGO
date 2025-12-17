# orders/serializers.py
from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ("id", "name", "price", "quantity", "line_total")

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ("id", "order_number", "user", "created_at", "status", "total_amount", "phone", "location", "items")
        read_only_fields = ("order_number", "created_at", "status", "total_amount")
