class PolicyNotFoundError(LookupError):
    """Raised when a requested policy does not exist."""

    def __init__(self, policy_id: str) -> None:
        self.policy_id = policy_id
        super().__init__(f"Policy {policy_id!r} not found")
