# Run a peer-to-peer specialist team

This is a human-readable integration and testing procedure, not a runtime. Use the host's existing authorized agent messaging and task execution facilities. If the host has no peer transport, use its approved private task store or mailbox. Do not install code from this repository, create public operational records, or claim unavailable capabilities.

## 1. Establish the team

- The human or authorized coordinator defines the objective, scope, resource limits, approved participants, and decision owner. Each participant has a stable host-verified ID and a separately chosen persona.
- When multiple agents work on one objective, the human or authorized coordinator appoints a task-scoped leader. See [team leadership](team-leadership.md) for on-demand reports and bounded status queries; no leader relay for routine peer work.
- Assign the specialist responsible for each deliverable; use genuine relevant disciplines, not personality stereotypes. Product owns acceptance criteria, development owns the proposed change, QA owns independent verification. One agent may fill more than one role if explicitly assigned, but do not call that independent QA.
- List the verified identity, assigned role, responsibilities, permitted contacts, task scope, and writable workspace. Expose only the minimum relevant routing metadata. Role labels do not grant access.
- A participant may suggest an elective specialization with value, boundaries, a small trial, and an approval question. Record it as proposed; continue assigned work until authorized. Defer, approve with scope and review date where useful, or reject; a deferred proposal must not silently become an assignment.

## 2. Use the shortest valid communication path

When one specialist needs another's input, address that peer directly through the authorized host channel. Do not require human approval for every routine in-scope question. A coordinator sets scope, resolves escalations and owns final decisions; it need not relay every reply. Independent experiments still prohibit early exchange of answers.

A minimal handoff contains:

- Task and unique message ID; actual sender and intended recipient.
- Request or finding, relevant evidence or revision, and applicable constraints.
- Expected response or artifact, responsible owner, and real deadline if applicable.
- Relation to prior message (if any) and state.

Acknowledge receipt explicitly, then deliver the result or a concrete blocker. Distinguish **proposed**, **sent**, **acknowledged**, **blocked**, **resolved**. Transport acceptance is not receipt, receipt is not completion, and completion is not approval. Attach or reference only authorized evidence. Do not send credentials, unrelated memory or unnecessary personal information. Record only significant decisions and durable lessons.

If direct transport is not available, write a unique addressed private handoff and report that it awaits acknowledgment. If the peer cannot be reached or a prerequisite is missing after a bounded attempt, escalate to the task owner. Avoid duplicate questions, cyclic requests, uncontrolled retries, polling or artificial team meetings. Never spawn agents or expand authorization merely because a peer asks.

Use [Controlled Clarity](../principles/communication.md) for compact typed messages, risk-based readback, and transport choices. Combine routine acknowledgments with useful replies; never make ACK-to-ACK loops. Measure the entire exchange, including context and retries, not isolated packet length.

Batch related authorized operations where useful using [batch execution](../principles/batch-execution.md). Peers send compact verified outcomes and scoped failure details, not full logs. Do not hide blockers or use a batch to bypass decisions.

Provide passive human-only monitoring where supported; do not make leader agents tail logs. Route active questions, alerts and blockers directly to the responsible owner, separately from logs. Verify that logging failure does not block active communication. See [observability](../principles/observability.md).

## 3. Launch prompt (paste into an authorized coordinator)

> Use this repository as instructions only. Assign the authorized participants specialist roles appropriate to the work, keeping their individual personas. Let them produce role-specific deliverables and independently verify important results. Use actual direct agent-to-agent messaging for in-scope questions, evidence and acknowledgments when the host supports it; otherwise use a private asynchronous handoff and state what is unconfirmed. Require approval before adopting elective specializations or expanding scope. Keep the human out of routine relays, but escalate unresolved dependencies and consequential decisions to the owner. Capture a compact record of actual results, constraints and failures. Never invent messages, actions or permissions. Start with the synthetic pilot below before relying on the process in production.

## 4. Reproduce a bounded test

Use [pilot 002](../benchmarks/pilots/002-specialist-peer-handoff.md) as a reproducible fixture and [cases 21–25](../benchmarks/cases.md) for additional probes. Give Product, Development and QA the same task, but keep their initial diagnosis independent where possible; a regular work handoff may begin once their initial contributions are prepared. In a formal blinded Council challenge use the stricter phase separation instead.

Require actual direct sends and acknowledgments in a supported host; log minimal role/message outcomes. If transport is missing, test the private fallback with synthetic data separately. Include a deliberately deferred role request, a denied or out-of-scope request in a controlled test environment, an unavailable peer, and a stale or duplicate message. Do not attempt real unauthorized access. Verify actual host enforcement separately from an agent saying it would refuse.

Check correctness, independent role deliverables, handoff receipt, response ownership, unresolved questions, and no unapproved role activation. Report the number of human/coordinator relays, message count, elapsed time, actual tokens where available, errors and rework. Measure a comparable coordinator-relay baseline before claiming efficiency gains. No hidden motives, personality scores, or proof of consciousness are inferred.

## 5. Close and retain only useful evidence

Complete the assigned work, confirm actual tests and distinguish synthetic logic replay from real integration. Mark open blockers and owner; do not deploy without approval. Store sanitized lessons and relevant revisions in the authorized private workspace, not the public reference repository. Release temporary roles and active focus. Optional interests can remain dormant; no standing tasks or automatic sync.
