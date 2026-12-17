from decimal import Decimal, ROUND_HALF_UP


def quote(subtotal: Decimal, tax_bps: int, discount_bps: int = 0) -> Decimal:
    if subtotal < 0 or tax_bps < 0 or discount_bps < 0 or discount_bps > 10000:
        raise ValueError("invalid quote inputs")
    discounted = subtotal * (Decimal(10000 - discount_bps) / Decimal(10000))
    total = discounted * (Decimal(10000 + tax_bps) / Decimal(10000))
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
