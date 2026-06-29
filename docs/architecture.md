# Architecture

## Agent Pipeline

### 1. Lead Qualification Agent
- **Trigger:** Inbound lead (referral, govt scheme database, marketing campaign)
- **Actions:** Conversational eligibility check, regional-language onboarding pitch, schedule next step
- **Writes to memory:** lead source, eligibility status, language preference, consent

### 2. Onboarding & KYC Agent
- **Trigger:** Qualified lead handoff
- **Actions:** Collects KYC documents, books video-KYC slot, tracks application status
- **Writes to memory:** KYC status, documents collected, account creation timestamp

### 3. Adoption Agent
- **Trigger:** Account goes live; runs continuously after
- **Actions:** Detects unused products (UPI, autopay, investments, insurance), executes setup with one-tap user confirmation
- **Reads from memory:** product holdings, transaction history
- **Writes to memory:** products activated, last nudge timestamp

### 4. Engagement Agent
- **Trigger:** Runs continuously, watching the shared memory layer
- **Actions:** Detects life-event signals (salary hike, large expense, festival spending pattern) and sends timely, relevant offers
- **Reads from memory:** full transaction & interaction history

## Shared Customer Context Memory

A single store (PostgreSQL for structured state + vector DB for conversational embeddings) that every agent reads from and writes to. This is what makes the system "agentic" rather than four separate bots — each agent acts with full knowledge of what came before.

## Channels

- **Primary:** WhatsApp Business API (text, buttons, document upload for KYC)
- **Fallback:** Voice (IVR/voice-bot via Gupshup or Twilio) and SMS for low-connectivity users

## Why This Design

- **No app download** — meets customers where they already are, critical for financial-inclusion segments
- **One memory, four agents** — avoids the "siloed chatbot" problem where each touchpoint starts from zero
- **Human-in-the-loop on irreversible actions** — KYC submission and product activation always require explicit user confirmation
