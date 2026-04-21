from __future__ import annotations

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Order
from .serializers import OrderCreateSerializer, OrderDecisionSerializer
from .workflow import evaluate_order


class OrderCreateView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = OrderCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        return Response(OrderCreateSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderEvaluateView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request, order_id: int):
        order = get_object_or_404(Order, pk=order_id)
        outcome = evaluate_order(order)
        order.last_decision = outcome["decision"]
        order.status = outcome["decision"]
        order.save(update_fields=["last_decision", "status", "updated_at"])

        serializer = OrderDecisionSerializer(
            {
                "order_id": order.id,
                "decision": outcome["decision"],
                "rationale": outcome["rationale"],
            }
        )
        return Response(serializer.data, status=status.HTTP_200_OK)
