"""Existing developer happy-path tests for OrderPulse."""

from orderpulse.pricing import average_unit_price, split_installments
from orderpulse.queue_manager import FulfillmentQueue
from orderpulse.refunds import calculate_restocking_fee
from orderpulse.shipping import build_dispatch_batch, normalize_postal_code


def test_split_installments_happy_path():
    assert split_installments(100.0, 4) == [25.0, 25.0, 25.0, 25.0]


def test_average_unit_price_happy_path():
    items = [{"name": "A", "price": 10.0}, {"name": "B", "price": 30.0}]
    assert average_unit_price(items) == 20.0


def test_normalize_postal_code_happy_path():
    assert normalize_postal_code(" 560001 ", "in") == "IN-560001"


def test_build_dispatch_batch_happy_path():
    result = build_dispatch_batch([{"batch_id": "B1", "order_id": 1}])
    assert result == {"batch_id": "B1", "order_count": 1}


def test_calculate_restocking_fee_happy_path():
    assert calculate_restocking_fee(100.0, 5) == 5.0
    assert calculate_restocking_fee(100.0, 10) == 15.0


def test_fulfillment_queue_happy_path():
    q = FulfillmentQueue()
    q.enqueue(101)
    q.enqueue(102)
    assert q.dequeue() == 101
    assert q.dequeue() == 102
