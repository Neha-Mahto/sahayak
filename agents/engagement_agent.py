"""
Engagement Agent — Pillar 03: Digital Engagement.

Monitors transaction patterns to detect life events (salary hike, large
expense, festival spending) and proactively reaches out with timely,
relevant offers — instead of generic, calendar-based campaigns.
"""

from agents.memory import CustomerContextStore


class EngagementAgent:
    def __init__(self, memory: CustomerContextStore):
        self.memory = memory

    def detect_life_events(self, customer_id: str) -> list:
        ctx = self.memory.get(customer_id)
        events = []
        # Placeholder heuristics — real version uses a trained behavioural model
        for txn in ctx.transaction_history[-10:]:
            if txn.get("type") == "credit" and txn.get("amount", 0) > txn.get("avg_credit", 0) * 1.5:
                events.append({"event": "salary_hike", "txn": txn})
            if txn.get("category") == "festival_spending":
                events.append({"event": "festival_season", "txn": txn})
        return events

    def send_engagement_offer(self, customer_id: str, event: dict) -> dict:
        self.memory.log_interaction(customer_id, agent="engagement",
                                     message=f"Sent offer for {event['event']}")
        return {"status": "offer_sent", "event": event["event"]}
