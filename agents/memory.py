"""
Shared Customer Context Memory.

All four agents (Lead Qualification, Onboarding & KYC, Adoption, Engagement)
read from and write to this layer so every stage of the journey has full
history on the customer. Backed by PostgreSQL (structured state) and a
vector DB (conversational embeddings) in the full implementation.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional


@dataclass
class CustomerContext:
    customer_id: str
    language: str = "en"
    lead_source: Optional[str] = None
    eligibility_status: Optional[str] = None
    kyc_status: Optional[str] = None
    products_held: List[str] = field(default_factory=list)
    products_available: List[str] = field(default_factory=list)
    transaction_history: List[Dict[str, Any]] = field(default_factory=list)
    interaction_log: List[Dict[str, Any]] = field(default_factory=list)
    last_updated: datetime = field(default_factory=datetime.utcnow)


class CustomerContextStore:
    """In-memory stand-in for the PostgreSQL + vector DB backed store."""

    def __init__(self) -> None:
        self._store: Dict[str, CustomerContext] = {}

    def get(self, customer_id: str) -> CustomerContext:
        if customer_id not in self._store:
            self._store[customer_id] = CustomerContext(customer_id=customer_id)
        return self._store[customer_id]

    def update(self, customer_id: str, **fields: Any) -> CustomerContext:
        ctx = self.get(customer_id)
        for key, value in fields.items():
            setattr(ctx, key, value)
        ctx.last_updated = datetime.utcnow()
        return ctx

    def log_interaction(self, customer_id: str, agent: str, message: str) -> None:
        ctx = self.get(customer_id)
        ctx.interaction_log.append(
            {"agent": agent, "message": message, "timestamp": datetime.utcnow().isoformat()}
        )
