# Passive observability and selective reporting

> Information should reach the appropriate recipient, at the appropriate time, in the smallest useful form. Having information available does not mean anyone needs to consume it.

Separate visibility, communication, reasoning and memory. A human or authorized leader may monitor work without requiring an agent to read, summarize or respond to logs. A log is never an alert channel, a question queue or a task assignment.

## Four separate paths

| Path | Purpose | Model context |
|---|---|---|
| Execution telemetry / logs | Timestamped operational facts, commands where safe, measurements, test outcomes, failure evidence | Not ingested by default |
| Human-only observation | Live tail, dashboard, progress from runtime events and compact human-facing reports | Delivered to the human outside model context where supported |
| Actionable communication | Direct questions, blockers, alerts, decisions, requests and confirmed handoffs | Routed only to the responsible agent or human when necessary |
| Selective memory | Durable knowledge, significant decisions and lessons | Lazy-loaded when relevant |

A leader should be able to tail a specific agent, task or authorized team view. Prefer an existing deterministic runtime or script to emit, filter and display events; do not ask a model to write routine status narration or continuously monitor workers. Human-only telemetry must not become a user prompt, peer message, background model call or automatically injected history. If the host cannot isolate human-only output, disclose that limitation and use the smallest supported report; do not claim zero model tokens or create a second service without approval.

## Passive log

Use existing authorized logging facilities, not the public reference repository. Tag events with task/run ID, verified agent ID, timestamp with zone, operation, status and relevant evidence reference; add only fields needed for observation or diagnostics. Use bounded retention, access isolation and redaction. Never include credentials, hidden instructions, private reasoning, unrelated user information or entire sensitive payloads. Do not log by default merely to prove activity. Keep logging overhead bounded.

A failed build may produce an ERROR event as historical execution evidence. An error entry is **not** a notification, request, acknowledgment, assignment or escalation. Do not embed questions or alerts in the log and expect a recipient to find them. Do not scan or poll logs with an AI to discover action items. Logging failure must not prevent independently sending a material actionable blocker. Where the host can detect a structured failure event directly, a deterministic rule may route one separate, deduplicated notification to the authorized owner; it must not rely on tailing the log as the communication path.

## Active communication

When a question, blocker or actual decision requires attention, use the approved direct peer or human communication channel, not the log. Send the smallest actionable packet: type, task/reference, what needs attention, material evidence or accessible pointer, owner and required response. Follow [Controlled Clarity](communication.md) for acknowledgment, critical readback and escalation. Do not alert everyone about every routine failure: distinguish expected/recoverable events from material unresolved dependencies, security/safety risks or decisions. Deduplicate repeated incidents, bound retries, close or correct the notification when resolved, and respect existing approvals.

A human-facing status update may be shown directly by the host or dashboard without notifying other agents. If the human asks an AI to interpret a log, that is an explicit reasoning task: retrieve only the relevant authorized time range, failure or artifact, and report the evidence and uncertainty. No automatic log ingestion, bulk transcript injection, background model polling or persistent memory promotion. A leader agent should receive actionable exceptions only when it owns the response; the human can still see the full authorized telemetry independently. If an active message cannot be delivered, use a permitted actionable private mailbox or report the blocker directly to the owner when possible. Do not silently substitute a passive log or call it acknowledged.

## Example: fictional build

- Runtime writes a timestamped test result: run B17, agent Dev, 38 passed, 2 failed, evidence reference.
- Human dashboard renders the result from the event; no other model needs to read it.
- If the two failures block release, send a distinct BLOCK to the responsible owner with the failed test IDs, outcome and decision needed. If a question about acceptance arises, send a Q to Product. Neither is sent via the log. The owner can open the exact diagnostics if needed.
- A normal successful run stays passive unless a deliverable, decision or scheduled report actually requires communication.

For multiple cooperating agents, the appointed leader can consolidate status on explicit human request; use verified task-state information first and ask only relevant workers for missing or stale facts. A future asynchronous dashboard may render passive snapshots directly and offer a separate ask-leader action. See [team leadership](../integration/team-leadership.md). Neither passive logging nor ordinary human viewing starts model work.

## Validate host behavior

Use synthetic task events and the [benchmark cases 33–35](../benchmarks/cases.md). Confirm that tailing and reviewing human-only logs do not trigger model calls or add model-context tokens, and that questions/alerts still deliver even if logging is disabled or inaccessible. Check targeted routing, duplicates, permissions, failure delivery, selective evidence retrieval and acknowledgment. Measure actual host input/output tokens, context bytes, alert latency, task correctness and dropped critical events; distinguish unknown instrumentation from measured zero. If the host cannot separate delivery routes, report the limitation. A Markdown protocol does not itself implement a dashboard, message bus or token isolation.
