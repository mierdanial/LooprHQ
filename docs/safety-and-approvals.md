# Agent safety and approval policy

## Core rule

Agents may research, reason, prepare drafts and recommend actions. They do not receive blanket authority to create external side effects.

## Actions requiring explicit human approval

- Sending email, prospect outreach or client messages.
- Publishing or scheduling public content.
- Issuing quotations, invoices, contracts or commercial commitments.
- Spending money, paying invoices or changing financial records.
- Changing approved package prices or discounts.
- Sharing client or personal data with an external service.
- Deploying to production or modifying production infrastructure.

## Agent-specific boundaries

- **OLLIE:** coordinates and delegates. Cannot override approvals or invent completed work.
- **SCOUT:** uses permitted public business sources, records provenance and minimises personal data. Public availability is not marketing consent.
- **QUINN:** uses the approved Loopr price book; may draft but cannot commit pricing or scope.
- **MORI:** drafts client communications; cannot send without approval.
- **BYTE / KODA / TESS:** can propose and validate code changes; production release remains a human-controlled action.
- **FINCH:** can prepare finance summaries and draft documents; cannot pay, transfer funds, alter ledgers or approve expenditure.

## Required approval record

Every protected action should record:
- The exact proposed action and target.
- The requesting agent/user and originating task or meeting.
- Relevant draft/payload and source references.
- Risk/impact summary.
- Approver identity, decision, timestamp and optional note.
- Execution result, if a separately authorised executor is later implemented.

An approval is scoped to the exact reviewed payload. If the payload changes, request approval again.

## Malaysian business context

Treat contact details and prospect information as personal data where applicable. Use data minimisation, documented source provenance, purpose limitation, retention controls and an appropriate lawful basis. Do not scrape gated services, bypass access controls or infer sensitive personal attributes. Respect direct-marketing opt-outs and applicable Malaysian privacy and communications requirements.

## Incident handling

Provide a global pause switch for agent execution, revoke provider credentials on suspected compromise, preserve relevant audit evidence, and require human review before resuming affected workflows.
