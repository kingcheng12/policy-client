from collections.abc import Iterable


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
        # TODO: Find and return the requested policy.
        # Raise PolicyNotFoundError if missing.
        raise NotImplementedError

    def get_claims(self, policy_id: str) -> tuple[Claim, ...]:
        # TODO: Return claims belonging to this policy.
        # Return an empty tuple when none exist.
        raise NotImplementedError