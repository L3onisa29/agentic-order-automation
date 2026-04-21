from __future__ import annotations

from decimal import Decimal
from typing_extensions import TypedDict

from langgraph.graph import END, START, StateGraph

from .models import Order


class OrderState(TypedDict, total=False):
    order_id: int
    customer_email: str
    total_amount: float
    items: list[dict]
    decision: str
    rationale: str


def validate_order(state: OrderState) -> OrderState:
    items = state.get("items", [])
    return {
        **state,
        "rationale": f"validated {len(items)} items for order intake",
    }


def decide_outcome(state: OrderState) -> OrderState:
    total_amount = Decimal(str(state.get("total_amount", 0)))
    items = state.get("items", [])

    if total_amount >= Decimal("500"):
        return {
            **state,
            "decision": Order.STATUS_NEED_DOCUMENTS,
            "rationale": "high value order requires additional verification",
        }

    if any(str(item.get("sku", "")).startswith("RET") for item in items):
        return {
            **state,
            "decision": Order.STATUS_RETURN_FLOW,
            "rationale": "return-oriented SKU detected in workflow simulation",
        }

    return {
        **state,
        "decision": Order.STATUS_CONFIRMED,
        "rationale": "inventory and customer profile passed the bootstrap checks",
    }


graph_builder = StateGraph(OrderState)
graph_builder.add_node("validate_order", validate_order)
graph_builder.add_node("decide_outcome", decide_outcome)
graph_builder.add_edge(START, "validate_order")
graph_builder.add_edge("validate_order", "decide_outcome")
graph_builder.add_edge("decide_outcome", END)

order_workflow = graph_builder.compile()


def evaluate_order(order: Order) -> dict[str, str]:
    result = order_workflow.invoke(
        {
            "order_id": order.id,
            "customer_email": order.customer_email,
            "total_amount": float(order.total_amount),
            "items": order.items,
        }
    )
    return {
        "decision": result["decision"],
        "rationale": result["rationale"],
    }
