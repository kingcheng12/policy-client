from datetime import date
from decimal import Decimal
from dataclasses import FrozenInstanceError

import pytest

from policy_client.models import Policy

def test_valid_policy():
    policy = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )

    assert policy.policy_id == "P001"

def test_invalid_date_range():
    with pytest.raises(ValueError):
        Policy(
            policy_id="P001",
            effective_date=date(2027, 1, 1),
            expiration_date=date(2026, 1, 1),
            premium=Decimal("1200"),
        )

def test_empty_policy_id():
    with pytest.raises(ValueError):
        Policy(
            policy_id=None,
            effective_date=date(2027, 1, 1),
            expiration_date=date(2026, 1, 1),
            premium=Decimal("1200"),
        )

def test_negative_premium():
    with pytest.raises(ValueError):
        Policy(
            policy_id="P001",
            effective_date=date(2027, 1, 1),
            expiration_date=date(2026, 1, 1),
            premium=Decimal("1200"),
        )

def test_zero_premium():
    policy = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("0"),
    )

    assert policy.premium == Decimal("0")

def test_expiration_date_equal_effective_date():
    with pytest.raises(ValueError):
        Policy(
            policy_id="P001",
            effective_date=date(2026, 1, 1),
            expiration_date=date(2026, 1, 1),
            premium=Decimal("1200"),
        )

def test_frozen_policy():
    policy = Policy(
            policy_id="P001",
            effective_date=date(2026, 1, 1),
            expiration_date=date(2027, 1, 1),
            premium=Decimal("1200"),
        )
    with pytest.raises(FrozenInstanceError):
        policy.policy_id = "P002"

def test_identical_policies():
    policy_1 = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("0"),
    )
    policy_2 = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("0"),
    )

    assert policy_1 == policy_2
