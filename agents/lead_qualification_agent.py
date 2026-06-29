"""
Lead Qualification Agent — Pillar 01: Customer Acquisition.

Engages warm leads (e.g. Jan Dhan / Mudra / PM Vishwakarma beneficiaries,
referrals) conversationally, checks eligibility, and converts interest into
an application. Hands off to the Onboarding & KYC Agent once qualified.
"""

from agents.memory import CustomerContextStore


class LeadQualificationAgent:
    def __init__(self, memory: CustomerContextStore):
        self.memory = memory

    def handle_inbound_lead(self, customer_id: str, lead_source: str, language: str) -> dict:
        """
        Entry point when a new lead is identified.

        In the full implementation this triggers an LLM-driven conversation
        (WhatsApp/voice) that checks scheme eligibility and collects basic
        consent before handing off to onboarding.
        """
        self.memory.update(customer_id, lead_source=lead_source, language=language)
        self.memory.log_interaction(customer_id, agent="lead_qualification",
                                     message=f"New lead from {lead_source}")

        eligibility_status = self._check_eligibility(customer_id)
        self.memory.update(customer_id, eligibility_status=eligibility_status)
        return {"customer_id": customer_id, "eligibility_status": eligibility_status}

    def _check_eligibility(self, customer_id: str) -> str:
        # Placeholder — real version calls scheme-eligibility APIs / rules engine
        return "eligible"
