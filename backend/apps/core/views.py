from __future__ import annotations

from django.conf import settings
from django.db import connection
from redis import Redis
from rest_framework.response import Response
from rest_framework.views import APIView


def check_database() -> str:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        return "ok"
    except Exception:
        return "unreachable"


def check_redis() -> str:
    try:
        Redis.from_url(settings.REDIS_URL).ping()
        return "ok"
    except Exception:
        return "unreachable"


class HealthView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response(
            {
                "status": "ok",
                "project": "agentic-order-automation",
                "services": {
                    "database": check_database(),
                    "redis": check_redis(),
                },
            }
        )
