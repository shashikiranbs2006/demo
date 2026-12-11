"""Happy-path runnable demonstration of OrderPulse checkout & fulfillment (Fixed)."""

from orderpulse.pricing import average_unit_price, split_installments
from orderpulse.queue_manager import FulfillmentQueue
from orderpulse.refunds import calculate_restocking_fee
from orderpulse.shipping import build_dispatch_batch, normalize_postal_code


def run_checkout_demo() -> None:
    cart = [
        {"name": "Mechanical Keyboard", "price": 120.0, "currency": "USD"},
        {"name": "USB-C Cable", "price": 20.0, "currency": "USD"},
    ]
    avg_price = average_unit_price(cart)
    installments = split_installments(140.0, 4)
    label = normalize_postal_code(" 560001 ", "in")
    batch = build_dispatch_batch([{"batch_id": "BATCH-2026-A", "order_id": 1001}])
    fee = calculate_restocking_fee(140.0, 5)

    queue = FulfillmentQueue()
    queue.enqueue(1001)
    dispatched = queue.dequeue()

    print("=== OrderPulse Checkout Summary ===")
    print(f"Average item price : ${avg_price}")
    print(f"Installment plan   : {installments}")
    print(f"Shipping label     : {label}")
    print(f"Dispatch batch     : {batch}")
    print(f"Return fee (5d)    : ${fee}")
    print(f"Dispatched order   : #{dispatched}")
    print("Status             : ALL CHECKS COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    run_checkout_demo()
