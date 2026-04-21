from rest_framework import serializers

from .models import Order


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ("id", "customer_email", "items", "total_amount", "status", "created_at")
        read_only_fields = ("id", "status", "created_at")


class OrderDecisionSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()
    decision = serializers.CharField()
    rationale = serializers.CharField()
