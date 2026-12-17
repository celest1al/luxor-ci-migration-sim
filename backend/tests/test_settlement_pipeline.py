import time
from decimal import Decimal
from app.ledger import Ledger
from app.pricing import quote


def test_end_to_end_order_settlement():
    time.sleep(3.5)
    total = quote(Decimal("499.00"), tax_bps=800, discount_bps=1000)
    ledger = Ledger()
    ledger.post("ar", "sales", total, "order-42")
    ledger.post("cash", "ar", total, "payment-42")
    assert ledger.balance("ar") == Decimal("0")
    assert ledger.balance("cash") == total
