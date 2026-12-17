# LOOPR AI HQ

A private internal virtual-agency workspace concept for **Loopr Digital**.

> Your digital agency. Powered by intelligent agents.

## Current build

This repository currently contains a polished, interactive frontend prototype:

- 13 named team members across five departments, with Ollie as the central Operator.
- Three.js floating-island workspace with selectable robot characters.
- Agent profiles and role-specific **local demo** chat.
- Department filters and organisation view.
- Local demo task creation and meeting setup.
- Responsive layout, reduced-motion styling, and clear prototype-mode disclosures.

## Run locally

The 3D scene loads Three.js as an ES module from a CDN, so serve the folder over HTTP:

```bash
python -m http.server 5173
```

Open http://localhost:5173.

## Important limitations

This is not yet a production AI agency platform. Chat replies are deterministic local demo responses. Tasks and meeting activity exist only in browser memory and reset on refresh. The current build does not include:

- Live LLM calls, agent-to-agent orchestration, or autonomous execution.
- Physical pathfinding, meeting attendance animation, or voice services.
- Authentication, a backend, persistent storage, or audit logs.
- Real approvals, external integrations, email sending, publishing, payments, or deployment.

Do not use it for real client data or operational decisions.

## Recommended implementation sequence

1. Establish an authenticated backend and persistent data model for agents, conversations, tasks, meetings, approvals, and audit events.
2. Add provider-agnostic server-side LLM integration with role prompts, bounded delegation, shared context, and auditable tool execution.
3. Implement character navigation, meeting-room seating, turn-taking, and event-driven animation.
4. Add opt-in speech-to-text and text-to-speech with transcript review and text fallback.
5. Enforce human approval for external communications, publishing, quotes, invoices, spending, client commitments, pricing changes, and production deployment.
6. Add automated tests, accessibility checks, security review, and deployment configuration.

## Business guardrails

- Starter: development from RM2,000; management RM199/month.
- Business: development from RM2,500; management RM399/month.
- Corporate: development from RM5,000; management RM999/month.
- Domain and renewal are separate at actual cost. Standard hosting is included only within package limits; additional infrastructure requires approval.
- Publicly visible contact information is not marketing consent. Lead research and outreach must respect applicable Malaysian privacy and direct-marketing requirements.
- Finance-related actions and all external/high-impact actions require explicit human approval.
