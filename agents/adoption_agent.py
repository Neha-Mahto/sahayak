"""
Adoption Agent — Pillar 02: Digital Adoption.

Runs continuously after the account goes live. Detects unused digital
products (UPI, autopay, investments, insurance, mobile banking) and
*executes* setup with one-tap user confirmation, rather than just sending
reminders.
"""

from agents.memory import CustomerContextStore

ALL_DIGITAL_PRODUCTS = ["upi", "autopay", "investments", "insurance", "mobile_banking"]


class AdoptionAgent:
    def __init__(self, memory: CustomerContextStore):
        self.memory = memory

    def scan_for_gaps(self, customer_id: str) -> list:
        ctx = self.memory.get(customer_id)
        gaps = [p for p in ALL_DIGITAL_PRODUCTS if p not in ctx.products_held]
        return gaps

    def offer_and_activate(self, customer_id: str, product: str, user_confirmed: bool) -> dict:
        if not user_confirmed:
            return {"status": "awaiting_confirmation", "product": product}

        ctx = self.memory.get(customer_id)
        ctx.products_held.append(product)
        self.memory.log_interaction(customer_id, agent="adoption",
                                     message=f"Activated {product}")
        return {"status": "activated", "product": product}
