"""Pricing for a NorthPeak order: tier discount, shipping, and the final total.

Money is Decimal throughout (see .claude/rules/money.md). The public entry point
is price_order(), which returns one PriceBreakdown rather than making the caller
stitch three separate numbers together.
"""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from types import MappingProxyType
from typing import Mapping

# Frozen so a caller cannot rewrite a discount rate at runtime.
TIER_DISCOUNTS: Mapping[str, Decimal] = MappingProxyType({
    "none": Decimal("0.00"),
    "silver": Decimal("0.05"),
    "gold": Decimal("0.10"),
    "platinum": Decimal("0.15"),
})

FREE_SHIPPING_FROM = Decimal("75.00")
FLAT_SHIPPING = Decimal("6.95")
CENTS = Decimal("0.01")


@dataclass(frozen=True)
class PriceBreakdown:
    """Every line of the calculation, so a caller never has to recompute one."""
    subtotal: Decimal
    tier: str
    discount: Decimal
    discounted_subtotal: Decimal
    shipping: Decimal
    total: Decimal


def _to_money(value, *, name: str) -> Decimal:
    """Return value as a Decimal, rejecting floats and negatives."""
    if isinstance(value, float):
        raise TypeError(
            f"{name} must not be a float (got {value!r}); "
            f"pass a Decimal or a string, e.g. Decimal('80.00')"
        )
    if isinstance(value, Decimal):
        amount = value
    elif isinstance(value, (int, str)):
        amount = Decimal(str(value))
    else:
        raise TypeError(f"{name} must be a Decimal, int or str; got {type(value).__name__}")

    if amount < 0:
        raise ValueError(f"{name} must not be negative; got {amount}")
    return amount


def member_discount(subtotal, *, tier: str) -> Decimal:
    """Return the discount amount for this subtotal at this member tier."""
    amount = _to_money(subtotal, name="subtotal")
    if tier not in TIER_DISCOUNTS:
        raise ValueError(
            f"tier must be one of {sorted(TIER_DISCOUNTS)}; got {tier!r}"
        )
    return amount * TIER_DISCOUNTS[tier]


def shipping_fee(discounted_subtotal) -> Decimal:
    """Return the shipping charge, which is zero from the free-shipping mark up."""
    amount = _to_money(discounted_subtotal, name="discounted_subtotal")
    if amount >= FREE_SHIPPING_FROM:
        return Decimal("0.00")
    return FLAT_SHIPPING


def price_order(subtotal, *, tier: str = "none") -> PriceBreakdown:
    """Return the full PriceBreakdown for one order, rounded once at the total."""
    amount = _to_money(subtotal, name="subtotal")
    discount = member_discount(amount, tier=tier)
    discounted = amount - discount
    shipping = shipping_fee(discounted)

    # Round ONCE, here, at the end. Nothing above this line is rounded.
    total = (discounted + shipping).quantize(CENTS, rounding=ROUND_HALF_UP)

    return PriceBreakdown(
        subtotal=amount,
        tier=tier,
        discount=discount,
        discounted_subtotal=discounted,
        shipping=shipping,
        total=total,
    )
