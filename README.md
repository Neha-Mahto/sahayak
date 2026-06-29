# Sahayak — Agentic AI Banking Companion

**SBI Hackathon @ Global Fintech Fest 2026** · Theme: Customer Acquisition, Digital Adoption & Digital Engagement

Sahayak is a multi-agent AI system that manages a customer's entire banking journey — from first contact to lifelong engagement — over WhatsApp and voice, in regional languages, with no app download required.

## Problem

Banks acquire, onboard, and engage customers through disconnected tools and teams. This makes acquisition expensive, leaves digital products under-adopted after onboarding, and reduces engagement to generic, calendar-based campaigns instead of moments that actually matter to the customer.

## Solution: Four Agents, One Memory

| Agent | Responsibility |
|---|---|
| **Lead Qualification Agent** | Engages warm leads, checks eligibility, converts interest into an application |
| **Onboarding & KYC Agent** | Captures data, schedules video-KYC, gets the account live |
| **Adoption Agent** | Detects unused products (UPI, autopay, investments) and sets them up with one-tap confirmation |
| **Engagement Agent** | Detects life events from transaction patterns and proactively re-engages with relevant offers |

All four agents read and write to a **shared Customer Context Memory** layer, so every stage of the journey has full history.

## Architecture

```
Lead Source → Lead Qualification Agent → Onboarding & KYC Agent → Core Banking (account live)
                                                                          │
                                              ┌───────────────────────────┴───────────────────┐
                                              ▼                                               ▼
                                      Adoption Agent  ⇄ Shared Customer Context Memory ⇄  Engagement Agent
```

See [docs/architecture.md](docs/architecture.md) for the full breakdown and [the idea deck](docs/Sahayak_Idea_Deck.pptx) for the visual version.

## Tech Stack

- **Agent orchestration:** LangGraph / CrewAI + LLM reasoning core
- **Channels:** WhatsApp Business API, Gupshup/Twilio (voice & SMS fallback)
- **Backend:** Python (FastAPI) microservices, Docker + Kubernetes
- **Data & memory:** PostgreSQL (transactional) + vector DB (Pinecone/Weaviate) for conversational memory
- **Identity & KYC:** DigiLocker, Aadhaar e-KYC, video-KYC integration
- **Hosting/security:** AWS/GCP, end-to-end encryption, RBI data-localisation compliant

## Repository Structure

```
sahayak/
├── agents/          # Agent definitions (lead qualification, onboarding, adoption, engagement)
├── docs/            # Architecture notes, idea deck
├── prototype/        # Prototype build (added during the 30-day build phase, if shortlisted)
└── README.md
```

## Status

🟡 **Idea-stage submission** — prototype build begins if shortlisted for Stage 2.

## Team

- Neha Mahto — Indira Gandhi Delhi Technical University for Women (IGDTUW) — Team Lead & Solution Design
- Anubhav Pathak — Swami Vivekanand Institute of Engineering & Technology (SVIET) — Technical Lead & AI/Agent Development
