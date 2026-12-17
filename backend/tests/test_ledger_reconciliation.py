import time
from decimal import Decimal
from app.ledger import Ledger


def test_large_batch_reconciliation():
    time.sleep(5.0)
    ledger = Ledger()
    for i in range(500):
        ledger.post("clearing", f"merchant-{i % 10}", Decimal("1.25"), f"tx-{i}")
    assert ledger.balance("clearing") == Decimal("625.00")
    assert sum(ledger.trial_balance().values()) == Decimal("0")


def test_idempotent_summary_order():
    time.sleep(1.5)
    ledger = Ledger()
    ledger.post("a", "b", Decimal("10.00"))
    ledger.post("b", "c", Decimal("4.00"))
    assert ledger.trial_balance() == {"a": Decimal("10.00"), "b": Decimal("-6.00"), "c": Decimal("-4.00")}
