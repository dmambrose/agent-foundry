# Task-scoped leadership and on-demand reporting

When two or more agents are working together on an authorized objective, appoint one accountable team leader for that objective. Leadership coordinates work, not thought. The leader may also be an assigned specialist, and does not need to be a separate agent. This is a host-independent instruction, not a dashboard, scheduler or running service.

## Appoint a leader

- The human or authorized coordinator appoints a verified agent ID before collaborative work begins; if delegated, use the existing authorized team assignment mechanism to choose an eligible participant. Confirm who owns coordination. Do not spawn or promote an agent merely to satisfy this rule.
- Record team/task ID, leader ID, participating agents and responsibilities, decision owner, workspace, scope, budget and appointment duration. Keep the record minimal and private. If no leader can be appointed, report the coordination gap and preserve authorized independent work; do not invent authority.
- The leader coordinates dependencies, identifies gaps, resolves routine conflicts within delegated scope, preserves dissent and verifies the team's deliverable. It reports current known progress when asked. It cannot expand permissions, approve its own consequential actions without authorization, control an agent's persona, or replace independent QA with its own assertion.
- Change or revoke the appointment explicitly; record the new owner and pending handoffs. A temporary absence is not evidence that the leader or task is complete. Hand over open items and release leadership at task end. No standing rank or automatic background work.

## Work without a reporting bottleneck

Agents communicate directly with appropriate peers where authorized. The leader does not relay every question or demand continuous status reports. Maintain a small trusted task-state record using host metadata or existing task tooling where available; record only meaningful state changes. Do not put operational records in the public reference repository.

Minimum task information when relevant:

| Field | Meaning |
|---|---|
| Task / owner / leader IDs | Verified accountability and scope |
| State | queued, active, blocked, review, completed, canceled, or unknown |
| Latest result and evidence | Verified artifact, revision, tests or concise finding; separate proposals |
| Dependency / blocker | Missing input and responsible owner, if material |
| Updated at / source | Actual time and source of the most recent confirmed state |

The host should enforce scoped state transitions, preserve prior evidence and reject stale/conflicting ownership updates. A proposed or queued assignment is not accepted; a worker's claim is not independent verification. If the host cannot enforce state, label it as reported rather than authoritative. Only request details from the owner when needed. Maintain one task focus and bounded coordination effort.

## When the human asks for status

1. Identify the requested team/task and reporting scope; use the existing verified task state first. For a simple human-only snapshot, the host may display records directly without a leader model call.
2. Determine which facts are current enough for the request. Reuse sufficient confirmed facts. Ask only the relevant subagents for missing or stale material facts, using the separate actionable peer channel. If the human explicitly asks for fresh status, confirm with the responsible workers as needed; do not pretend an old snapshot is live.
3. Use bounded concurrent queries when supported; give each request a unique ID and known return expectation. Do not interrupt agents unnecessarily, request complete logs, poll repeatedly or force all agents to respond if the snapshot already answers the question. If a worker cannot respond, report last confirmed state and freshness or unknown, not a guessed result.
4. Return a short consolidated report to the requester: actual completed/verified work, in-progress items, blockers and decisions needed, with owner and as-of time for stale or uncertain facts. Distinguish reported from verified, expected from actually delivered, and task completion from approval. Do not invent percentages, deadlines or received messages.
5. Close the reporting request when answered, canceled or at its bounded timeout. If still waiting, provide a partial snapshot and identify pending sources; do not claim completion or continuously run without an authorized host facility. An urgent material blocker is notified separately to its decision owner, not saved for a future status request.

Example (fictional): "Door-17 — Development: proposed fix at revision abc (QA pending); QA: regression reproduced, waiting on build; Product: acceptance confirmed. Blocker: build unavailable; owner Dev. QA status confirmed 10:04; Dev status last confirmed 10:01." Include only actual facts in a live report. No team-wide broadcast if a single human asked.

## Future asynchronous dashboard

Keep these paths independent:

- **Passive live view:** runtime emits authorized telemetry for a human to tail; it does not automatically invoke the leader or inject logs into any model.
- **Task snapshot view:** deterministic host reads scoped task-state records, timestamps and evidence links and shows them directly to the human. Display stale/unknown/partial states honestly. Updates from actual task events need not consume model tokens.
- **Refresh or ask leader:** explicit human request creates a bounded status request to the appointed leader. Leader reads relevant state, asks only workers needed to resolve missing or stale facts, then returns the compact response. A dashboard can show pending/complete/partial/failed/canceled request status with a correlation ID. A fresh human request is not authorization to restart workers, expand scope or run forever.
- **Active alerts and questions:** independent delivery to the authorized owner via peer or human channels; never use passive log tail as an alert path. Duplicate events should not generate duplicate work or alerts.

The future host may implement asynchronous requests, authenticated routing, task-state updates, cancellation, freshness, rate limits, retention and access controls. No dashboard, background scheduler or telemetry isolation is installed by this Markdown. If the host lacks direct messaging, use an approved actionable private mailbox and report unconfirmed delivery; if no route exists, state the gap. Use [passive observability](../principles/observability.md), [Controlled Clarity](../principles/communication.md) and [peer collaboration](peer-collaboration.md) on demand only.

## Evaluation

Use [benchmark cases 39–41](../benchmarks/cases.md) with synthetic records. Verify appointment and scope, direct peer work without unnecessary leader relays, accurate snapshot and staleness, selective fresh-status queries, pending/partial result, reassignment and cancellation. Check passive tailing does not invoke an AI, and that a material alert reaches the owner even when logging is unavailable. Measure actual model calls/tokens and full response latency where supported; label unavailable metrics. A leader is accountable for coordination and honest reports, not the individual judgments of every worker.
