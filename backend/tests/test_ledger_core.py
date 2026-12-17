import time
from decimal import Decimal
import pytest
from app.ledger import Ledger


def test_post_balances_zero_sum():
    time.sleep(1.5)
    ledger = Ledger()
    ledger.post("cash", "revenue", Decimal("125.50"), "invoice-1")
    assert ledger.balance("cash") == Decimal("125.50")
    assert ledger.balance("revenue") == Decimal("-125.50")
    assert sum(ledger.trial_balance().values()) == Decimal("0")


def test_rejects_non_positive_amount():
    time.sleep(1.0)
    ledger = Ledger()
    with pytest.raises(ValueError, match="positive"):
        ledger.post("cash", "revenue", Decimal("0"))


@pytest.mark.skip(reason="multi-currency FX settlement not enabled yet")
def test_fx_settlement_rounding():
    assert False
