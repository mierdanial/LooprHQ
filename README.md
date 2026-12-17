# LOOPR AI HQ

A private internal AI-agency workspace for **Loopr Digital**.

> Your digital agency. Powered by intelligent agents.

## Repository status

The project now contains two layers:

### Experience prototype
- Premium responsive workspace UI with a Three.js floating-island scene.
- Thirteen named agents across five departments, coordinated by OLLIE.
- Agent profiles, local demo conversations, department filters and organisation view.
- Local demo task creation and meeting setup.

### Backend foundation
- FastAPI service with a 13-agent role registry and role-specific system instructions.
- SQLAlchemy persistence models for tasks, meetings, conversations, approvals and audit events.
- OpenAI-compatible server-side model gateway. The model is deliberately unavailable until configured.
- Human-approval records for protected actions.
- API tests and a GitHub Actions test workflow.

## Run the frontend prototype

From the repository root:

```bash
python -m http.server 5173
```

Open http://localhost:5173.

## Run the backend locally

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs  
Health check: http://127.0.0.1:8000/health

In local development, API access is open by design when `LOOPR_API_TOKEN` is unset. Do not expose that development configuration to the public internet. Production startup refuses to run without a token. A proper OIDC identity and role-based access system is still required before production.

## Configure a model provider

Set these values in the backend environment, never in frontend JavaScript:

```env
LLM_BASE_URL=https://api.openai.com/v1
LLM_API_KEY=your-server-side-secret
LLM_MODEL=your-enabled-model
```

The API uses an OpenAI-compatible `/chat/completions` endpoint. If no key/model is configured, chat returns HTTP 503 rather than pretending an agent answered.

## Important limitations

This is an engineering foundation, not a production-ready autonomous agent platform.

- The frontend currently uses local demo responses and browser-memory task/meeting actions; it is not yet wired to the backend.
- The backend supports persisted task/meeting/conversation/approval records, but agent-to-agent orchestration and actual external-action execution are not implemented.
- Approval decisions record a human decision; they do not trigger the protected action.
- The API's shared bearer-token gate is a development foundation, not a substitute for OIDC, user roles, session security or tenant isolation.
- SQLite is the local default. Production should use managed PostgreSQL with schema migrations, backups and retention controls.
- Character pathfinding, meeting-room attendance, voice, notifications and production deployment are not implemented.

Do not use this prototype for real client data or operational decisions.

## Safety and business guardrails

- External messages, outreach, publishing, quotations, invoices, contracts, spending, financial changes, pricing changes, client-data sharing and production deployment require explicit human approval.
- SCOUT should use permitted public business sources, record provenance, minimise personal data and respect direct-marketing opt-outs.
- FINCH may prepare finance drafts and summaries but must never make payments or change financial records.
- Official packages: Starter from RM2,000 + RM199/month; Business from RM2,500 + RM399/month; Corporate from RM5,000 + RM999/month. Domain/renewal is separate at actual cost; additional infrastructure requires approval. Agents must not change approved pricing.

## Engineering roadmap

See [target architecture](docs/architecture.md) and [agent safety policy](docs/safety-and-approvals.md).

1. Replace shared-token development access with OIDC authentication, user roles and workspace isolation.
2. Add Alembic migrations, PostgreSQL, backups, rate limits and structured observability.
3. Wire the frontend to the API; implement conversation retrieval, streaming and real task states.
4. Add a durable bounded workflow runner with retries, cancellation, budgets and idempotency.
5. Build meeting orchestration with agent contributions, synthesis and human-reviewed action items.
6. Add controlled tool adapters, per-agent permissions and approval-scoped execution.
7. Implement movement/pathfinding, voice as an optional layer, browser/e2e tests and production deployment hardening.
