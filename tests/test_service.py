from datetime import date
from decimal import Decimal

import pytest

from policy_client.exceptions import PolicyNotFoundError
from policy_client.models import Policy, Claim
from policy_client.repository import InMemoryPolicyRepository
from policy_client.service import PolicyService


@pytest.fixture
def policy():
    return Policy(
        policy_id="P001",
        effective_date=date(2026, 1, 1),
        expiration_date=date(2027, 1, 1),
        premium=Decimal("1200"),
    )


@pytest.mark.parametrize("on_date", [date(2026, 1, 1), date(2026, 6, 15)])
def test_policy_active(policy, on_date):
    repository = InMemoryPolicyRepository(
        policies=[policy],
        claims=[],
    )

    service = PolicyService(repository)

    assert service.is_active(
        "P001",
        on_date,
    ) is True


@pytest.mark.parametrize(
    "on_date",
    [date(2025, 12, 31), date(2027, 1, 1), date(2027, 6, 15)],
)
def test_policy_not_active(policy, on_date):
    repository = InMemoryPolicyRepository(policies=[policy], claims=[])
    service = PolicyService(repository)

    assert service.is_active("P001", on_date) is False


def test_total_claim_amount_with_multiple_claims(policy):
    claims = [
        Claim("C001", "P001", date(2026, 2, 1), Decimal("100.25")),
        Claim("C002", "P001", date(2026, 3, 1), Decimal("200.50")),
        Claim("C003", "P002", date(2026, 4, 1), Decimal("999.00")),
    ]
    repository = InMemoryPolicyRepository(policies=[policy], claims=claims)
    service = PolicyService(repository)

    assert service.total_claim_amount("P001") == Decimal("300.75")


def test_total_claim_amount_with_missing_policy(policy):
    repository = InMemoryPolicyRepository(policies=[policy], claims=[])
    service = PolicyService(repository)

    with pytest.raises(PolicyNotFoundError) as exc_info:
        service.total_claim_amount("missing")

    assert exc_info.value.policy_id == "missing"


def test_total_claim_amount_with_no_claims(policy):
    repository = InMemoryPolicyRepository(policies=[policy], claims=[])
    service = PolicyService(repository)

    amount = service.total_claim_amount("P001")

    assert amount == Decimal("0")
    assert isinstance(amount, Decimal)
