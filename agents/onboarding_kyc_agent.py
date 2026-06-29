"""
Onboarding & KYC Agent — bridges Pillar 01 (Acquisition) into account opening.

Completes data capture and document collection, and schedules video-KYC, in
the customer's preferred language, with minimal human handoff.
"""

from agents.memory import CustomerContextStore


class OnboardingKycAgent:
    def __init__(self, memory: CustomerContextStore):
        self.memory = memory

    def decide_escalation(self, customer_id: str, hesitation_signal: float) -> str:
        """
        Autonomous decision point: handle the KYC step itself, or escalate to
        a human agent. `hesitation_signal` (0-1) is produced upstream from
        conversational cues (repeated questions, long pauses, "I don't
        understand"-type replies) — not a fixed script branch.
        """
        ctx = self.memory.get(customer_id)
        decision = "escalate_to_human" if hesitation_signal > 0.6 else "continue_self_serve"
        self.memory.log_interaction(
            customer_id, agent="onboarding_kyc",
            message=f"Escalation decision: {decision} (hesitation={hesitation_signal:.2f})",
        )
        return decision

    def start_onboarding(self, customer_id: str) -> dict:
        ctx = self.memory.get(customer_id)
        if ctx.eligibility_status != "eligible":
            return {"status": "blocked", "reason": "not yet qualified"}

        self.memory.log_interaction(customer_id, agent="onboarding_kyc",
                                     message="Started document collection")
        self.memory.update(customer_id, kyc_status="documents_collected")

        slot = self._schedule_video_kyc(customer_id)
        return {"status": "kyc_scheduled", "slot": slot}

    def _schedule_video_kyc(self, customer_id: str) -> str:
        # Placeholder — real version integrates with SBI's video-KYC scheduling system
        return "next available slot"

    def complete_kyc(self, customer_id: str) -> dict:
        self.memory.update(customer_id, kyc_status="verified")
        self.memory.log_interaction(customer_id, agent="onboarding_kyc",
                                     message="KYC verified, account live")
        return {"status": "account_live"}
