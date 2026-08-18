from decimal import Decimal

import pytest

from northpeak.pricing import member_discount, price_order, shipping_fee


def test_gold_members_get_ten_percent_off():
    assert member_discount(Decimal("200.00"), tier="gold") == Decimal("20.00")


def test_an_unknown_tier_is_rejected():
    with pytest.raises(ValueError, match="tier"):
        member_discount(Decimal("100.00"), tier="diamond")


def test_shipping_is_free_from_the_threshold_upwards():
    # A threshold needs three cases: below, exactly on, above.
    assert shipping_fee(Decimal("74.99")) == Decimal("6.95")
    assert shipping_fee(Decimal("75.00")) == Decimal("0.00")
    assert shipping_fee(Decimal("75.01")) == Decimal("0.00")


def test_the_discount_is_applied_before_shipping_is_decided():
    # 80.00 - 10% = 72.00, which falls BELOW the 75.00 free-shipping mark,
    # so shipping is charged: 72.00 + 6.95 = 78.95
    assert price_order(Decimal("80.00"), tier="gold").total == Decimal("78.95")
