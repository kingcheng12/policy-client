from datetime import date
from decimal import Decimal

import pytest

from policy_client.models import Policy, Claim
from policy_client.repository import InMemoryPolicyRepository
from policy_client.exceptions import PolicyNotFoundError


def test_get_policy():
    policy = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )

    repo = InMemoryPolicyRepository(
        policies=[policy],
        claims=[],
    )

    result = repo.get_policy("P001")

    assert result == policy

def test_get_policy_not_found():
    repo = InMemoryPolicyRepository(
        policies=[],
        claims=[],
    )

    with pytest.raises(PolicyNotFoundError):
        repo.get_policy("P001")

def test_get_claims():
    policy = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )

    claim_1 = Claim(
        claim_id="C001",
        policy_id="P001",
        loss_date=date(2026, 6, 1),
        amount=Decimal("500"),
    )

    claim_2 = Claim(
        claim_id="C002",
        policy_id="P001",
        loss_date=date(2026, 7, 1),
        amount=Decimal("600"),
    )

    claim_3 = Claim(
        claim_id="C003",
        policy_id="P002",
        loss_date=date(2026, 7, 1),
        amount=Decimal("600"),
    )

    repo = InMemoryPolicyRepository(
        policies=[policy],
        claims=[claim_1, claim_2, claim_3],
    )

    result = repo.get_claims("P001")

    assert claim_1 in result
    assert claim_2 in result
    assert claim_3 not in result

def test_empty_claims():
    policy_1 = Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )

    policy_2 = Policy(
        policy_id="P002",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )


    claim_1 = Claim(
        claim_id="C001",
        policy_id="P001",
        loss_date=date(2026, 6, 1),
        amount=Decimal("500"),
    )

    claim_2 = Claim(
        claim_id="C002",
        policy_id="P001",
        loss_date=date(2026, 7, 1),
        amount=Decimal("600"),
    )


    repo = InMemoryPolicyRepository(
        policies=[policy_1, policy_2],
        claims=[claim_1, claim_2],
    )

    result = repo.get_claims("P002")

    assert len(result) == 0