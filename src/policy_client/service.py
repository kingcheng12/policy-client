from datetime import date
from decimal import Decimal

from .repository import PolicyRepository
from .exceptions import PolicyNotFoundError


class PolicyService:
    def __init__(self, repository: PolicyRepository) -> None:
        self._repository = repository

    def is_active(self, policy_id: str, on_date: date) -> bool:
        policy = self._repository.get_policy(policy_id)

        return (
            policy.effective_date <= on_date
            < policy.expiration_date
        )

    def total_claim_amount(self, policy_id: str) -> Decimal:
        self._repository.get_policy(policy_id)

        claims = self._repository.get_claims(policy_id)
        return sum((claim.amount for claim in claims), Decimal("0"))
