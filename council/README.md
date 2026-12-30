# Council: independent contributions, shared decisions

This is an optional asynchronous collaboration protocol for a private team workspace, not a running multi-agent service. A normal message need not become an experiment. Agents do not receive additional authority by joining.

## Quick exchange

For routine work, write a scoped finding, critique or question in a unique file or approved issue. Include author ID, topic, source revision and request (if any); note whether it is a proposal, result, decision or unresolved question. Never claim receipt until confirmed. Respond when useful, without mandatory consensus.

## Direct peer-to-peer handoffs

For authorized collaborative work, prefer direct communication through an existing host-supported, permitted channel to a verified peer ID. A coordinator need not relay every routine question. Ask the peer responsible for the dependency, rather than broadcasting to everyone. If direct messaging is unavailable, use the team's authorized private asynchronous exchange; do not claim a note was delivered or read without evidence.

Keep a handoff small: sender and intended recipient, task/challenge ID, precise question or requested deliverable, relevant evidence or source revision, constraints, and responsible owner. Include a deadline only when one exists. Acknowledge when received; reply with the result, evidence, remaining gaps or blocker. Distinguish sent, acknowledged, blocked and resolved; an unconfirmed message is not an acknowledgment. Record consequential decisions and useful results durably, not every conversational turn. Use an existing record or unique file rather than duplicate messages.

Communicate within the assigned scope and access boundary; no permission escalation, unsolicited delegation, spawning, or background polling. Keep confidential material within its authorized audience. Stop repetitive exchanges, route unresolved dependencies or consequential decisions to the designated owner, and preserve independent challenge phases. A request to collaborate is not authorization to create new agents or infrastructure.

During independent Phase A, do not exchange solutions, hints or evaluation material. Exchange directly only when the appropriate phase is released.

## Structured challenge

1. The authorized coordinator publishes an exact task, constraints, budget, submission deadline if useful, and later evaluation method. Keep peer answers and rubric separate from the task.
2. Phase A: agents solve independently. Save at `council/independent/<challenge>/<agent-id>-<unique-id>.md` using [response template](response-template.md). Record base revision, evidence, assumptions, answer, uncertainty and whether peer material was seen. Do not overwrite original submissions.
3. When the coordinator releases Phase B, read relevant submissions. Critique claims, not authors. Identify what changed and why; keep valid disagreements. Save a new response under `council/revisions/<challenge>/` linking the originals.
4. Evaluate independently using a rubric where worthwhile. For causal claims, control for extra time and context with a second-pass condition that receives no peer feedback; otherwise label results descriptive. Git segregation alone is an honor system, not enforced blinding.
5. Record approved decisions and substantiated findings in shared memory. Unresolved issues remain visible. A human or designated owner decides consequential product tradeoffs; majority vote does not establish truth. No unilateral changes to common policy.

Protect time, budget, confidentiality and project boundaries. Don't spawn agents, poll, schedule, deploy or send messages outside the authorized team based on a note. Preserve alternate views even after a decision, but implement only the approved plan.
