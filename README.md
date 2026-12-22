# 🛡️ Amani Voice

**Integrated GBV Support Platform for Kenya & East Africa**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Privacy](https://img.shields.io/badge/privacy-first-teal)]()
[![Focus](https://img.shields.io/badge/focus-GBV_Support-blue)]()

> Voice panic, encrypted evidence vault, safe-house matching, and Swahili hotline quality assurance — built for NGOs, counties, and legal aid organizations.

Amani Voice combines three high-impact tools into one privacy-first platform:

1. **Voice Panic & Encrypted Evidence Vault** — Secure voice capture, cryptographic hashing of evidence, and routing to police/legal aid.
2. **Safe-House Voice Matcher** — Intelligent matching of survivors to available shelters using voice preference and availability signals.
3. **Swahili Hotline QA** — Automated scoring of hotline response quality in Swahili to improve service standards.

## Why This Matters
Survivors need discreet, fast, and trustworthy pathways. Organizations need tools that protect evidence integrity and improve response quality without compromising privacy.

## Revenue Model
- County / NGO deployment: KES 2M–8M per year
- Multi-county or UN-supported package: KES 20M+ per year
- Hotline QA module alone: KES 1M–4M per year

## Multi-Language Stack
- **Python** — Evidence hashing simulation, matching engine, QA scoring (`engine/`)
- **HTML + CSS + JS** — Professional, accessible multi-page interface
- Ready for expansion with real RingCentral, Grok Voice, Calendly, and secure storage

## Pages
- `/` — Platform overview
- `/vault` — Evidence vault demo
- `/matcher` — Safe-house matching
- `/qa` — Hotline quality dashboard

## Quick Start
```bash
git clone https://github.com/5gori/amani-voice-gbv-platform.git
cd amani-voice-gbv-platform
python3 engine/evidence_vault.py
python3 engine/matcher.py
```

Deploy to Vercel for a live demo.

**Safety, dignity, and evidence integrity first.**

Star the repository if you work in GBV response, legal aid, or county gender departments across East Africa.
