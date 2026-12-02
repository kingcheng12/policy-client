from typing import Protocol

from .models import Policy, Claim


class PolicyRepository(Protocol): # use this for dependency injection

    def get_policy(self, policy_id: str) -> Policy:
        ...

    def get_claims(self, policy_id: str) -> tuple[Claim, ...]:
        ...

from collections.abc import Iterable

from .exceptions import PolicyNotFoundError
from .models import Claim, Policy

class InMemoryPolicyRepository:

    def __init__(
        self,
        policies: Iterable[Policy],
        claims: Iterable[Claim],
    ) -> None:
        self._policies = {
            policy.policy_id: policy
            for policy in policies
        }
        self._claims = tuple(claims)

    def get_policy(self, policy_id: str) -> Policy:
        try:
            return self._policies[policy_id]
        except KeyError:
            raise PolicyNotFoundError(policy_id) from None

    def get_claims(self, policy_id: str) -> tuple[Claim, ...]:
        return tuple(claim for claim in self._claims if claim.policy_id == policy_id)
