from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal(1).scaleb(-2)

def money(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)

def quote(rate, days, deposit, discount_pct=0):
    if days < 1:
        raise ValueError('days must be positive')
    rental = money(rate) * days
    discount = Decimal(str(discount_pct)) / 100
    return money((rental + money(deposit)) * (1 - discount))
