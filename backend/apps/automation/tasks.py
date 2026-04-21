from __future__ import annotations

from celery import shared_task


@shared_task
def sync_external_inventory() -> dict[str, object]:
    return {
        "status": "ok",
        "records_processed": 0,
        "source": "mock-external-system",
    }
