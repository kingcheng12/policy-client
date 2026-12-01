from dataclasses import dataclass
from datetime import date
from decimal import Decimal

@dataclass(frozen=True) # generate __repr__, __eq__
class Policy:
    policy_id: str
    effective_date: date
    expiration_date: date
    premium: Decimal

    def __post_init__(self): # check after object creation
        if self.effective_date >= self.expiration_date:
            raise ValueError("Effective date must be before to expiration date")

        if self.premium < 0:
            raise ValueError("Premium cannot be negative")

@dataclass(frozen=True) # immutable fields after object creation
class Claim:
    claim_id: str
    policy_id: str
    loss_date: date
    amount: Decimal