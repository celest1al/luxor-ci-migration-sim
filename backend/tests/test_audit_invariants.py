import time
from decimal import Decimal
from app.ledger import Ledger


def test_self_transfer_rejected():
    time.sleep(1.5)
    ledger = Ledger()
    try:
        ledger.post("cash", "cash", Decimal("5.00"))
    except ValueError as exc:
        assert "differ" in str(exc)
    else:
        raise AssertionError("expected ValueError")
