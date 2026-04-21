from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_email", "total_amount", "status", "updated_at")
    search_fields = ("customer_email", "status")
    list_filter = ("status",)
