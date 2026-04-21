from django.urls import path

from .views import OrderCreateView, OrderEvaluateView

urlpatterns = [
    path("", OrderCreateView.as_view(), name="order-create"),
    path("<int:order_id>/evaluate/", OrderEvaluateView.as_view(), name="order-evaluate"),
]
