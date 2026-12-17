# LOOPR AI HQ — target architecture

## Product boundary

LOOPR AI HQ is a private internal operations product for Loopr Digital. It is not the public company website and must not expose internal agent or client data through public navigation.

## Current implementation status

| Capability | Status |
|---|---|
| Polished interactive 3D frontend | Prototype |
| Thirteen-agent role registry | Implemented in frontend and API |
| Persistent tasks, meetings, conversations, approvals, audit events | API data models; SQLite by default |
| Server-side provider adapter | OpenAI-compatible chat-completions adapter |
| Live model | Disabled until server credentials and model are configured |
| Human approval records | API foundation; no external action executor |
| Authentication | Shared bearer-token gate foundation; replace before multi-user production |
| Agent-to-agent orchestration | Not implemented |
| Voice, movement/pathfinding, live meeting attendance | Not implemented |
| Production deployment | Not configured |

## Logical architecture

- **Experience layer:** responsive web client; 3D world is progressive enhancement, with a usable roster and organisation view as fallback.
- **API layer:** FastAPI endpoints validate requests and enforce access checks.
- **Agent registry:** stable agent IDs, role-specific system instructions, responsibilities and department ownership.
- **Model gateway:** provider-agnostic server-side adapter. API keys never belong in browser code.
- **Persistence:** SQLAlchemy models for tasks, meetings, conversations, approvals and audit events. SQLite is a development default; use managed PostgreSQL and migrations before production.
- **Governance layer:** protected-action registry, explicit approval records, immutable-style audit event history. An approval decision does not itself execute an action.
- **Future orchestration:** bounded workflow graph with typed tool contracts, per-agent permissions, maximum delegation depth, timeouts, budgets and human checkpoints.

## Recommended next engineering milestones

1. Add a real identity provider (OIDC) with user roles, session management, CSRF strategy and tenant/workspace boundaries.
2. Introduce Alembic migrations and PostgreSQL. Add backup/restore and retention policies.
3. Add conversation retrieval, streaming, token/cost telemetry, rate limits and provider fallback.
4. Build a durable workflow runner (e.g. queued jobs) with idempotency keys, retries, cancellation and trace IDs.
5. Add meeting orchestration: agenda -> individual agent contributions -> synthesis -> human review -> approved task creation.
6. Implement the frontend API client and replace local-only demo actions with API-backed states.
7. Add browser/e2e tests, threat modelling, dependency scanning, secrets scanning and deployment hardening.

## Non-goals for the first production release

Do not start with unrestricted autonomous agents, arbitrary browser/computer access, self-modifying prompts, or agents that can directly contact customers. Start with draft-and-review workflows and expand permissions only when auditability and rollback are proven.
