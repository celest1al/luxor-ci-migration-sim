import time
from decimal import Decimal
import pytest
from app.pricing import quote


@pytest.mark.parametrize(
    "subtotal,tax_bps,discount_bps,expected",
    [
        (Decimal("100.00"), 825, 0, Decimal("108.25")),
        (Decimal("250.00"), 1000, 1500, Decimal("233.75")),
        (Decimal("19.99"), 700, 500, Decimal("20.32")),
    ],
)
def test_quote_matrix(subtotal, tax_bps, discount_bps, expected):
    time.sleep(1.2)
    assert quote(subtotal, tax_bps, discount_bps) == expected


def test_invalid_discount_rejected():
    with pytest.raises(ValueError):
        quote(Decimal("10.00"), 500, 12000)
