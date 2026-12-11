"""Warehouse fulfillment queue manager (Fixed)."""

from typing import List, Optional


class FulfillmentQueue:
    """FIFO queue tracking orders waiting for warehouse dispatch."""

    def __init__(self) -> None:
        self.pending: List[int] = []

    def enqueue(self, order_id: int) -> None:
        """Add an order ID to the fulfillment queue."""
        self.pending.append(order_id)

    def dequeue(self) -> Optional[int]:
        """Pop and return the next order ID for dispatch, or None if empty."""
        if not self.pending:
            return None
        return self.pending.pop(0)
