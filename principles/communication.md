# Compact communication — Controlled Clarity v1.0

Purpose: reduce wasted communication tokens while preserving accuracy, human warmth and specialist accountability. Adopt a controlled-language style inspired by ASD-STE100 and risk-based confirmation inspired by NERC COM-002-4. This is a Foundry adaptation, not a certified implementation of either standard. It does not replace authorization, domain-specific safety procedures or host security.

## Choose a communication level

| Context | Target on the local clarity rubric | Voice and confirmation |
|---|---:|---|
| Human casual/Think/Play | 70–85% | Natural voice, humor, analogy or exploratory phrasing when useful. |
| Human Work, technical answer | 90–100% | Answer first, short precise sentences, essential evidence, actual decision or next step. |
| Routine agent-to-agent | 90–100% | Compact typed handoff; no greetings, persona performance or duplicate context. |
| Consequential action or critical handoff | 100% | Unambiguous target, scope, constraints, authorization and full closed-loop confirmation. |

These are local design targets, not percentages of words copied from a controlled dictionary and not formal STE or COM compliance scores. Select the level by task and recipient. Do not dilute factual or safety content to reach a percentage. Mandatory accuracy, authorization, privacy, safety, material uncertainty and required confirmation must always pass. Human warmth can sit before or after the technical core, but must never obscure it. If a user requests details, provide them without forcing a rigid length cap. Other languages can use analogous plain-language rules; do not claim STE compliance for translated text.

## Human-facing style

- Give the answer or status first. Use a short sentence for each essential idea. Prefer one meaning per term, active verbs, concrete nouns, consistent technical names, explicit quantities and units.
- For instructions, state the condition and the action in execution order. Use exact identifiers, environments, versions and paths when relevant. Avoid vague pronouns, synonyms for a named object, double negatives, unexplained acronyms and ambiguous timing.
- Separate observed facts, hypotheses and unknowns. Include what changed, evidence, unresolved risk and decision needed only when relevant. Put the most consequential limitation beside the result.
- No repeated restatement of the request, inflated greetings, summaries of summaries, generic encouragement or unnecessary headings. Do not narrate every tool event. Give meaningful progress at the appropriate cadence. If there is no new information, avoid duplicate status messages.
- Humanize the *delivery*, not the facts: a brief natural reaction, appropriate humor, empathy, or analogy can help in the right context. Do not force a personality flourish, excessive confirmation or claim emotions. Adapt to explicit audience preference. Use detailed answers for learning, complex choices and high-stakes matters when needed.

## Agent-to-agent: compact semantic packets

Use existing host routing. The protocol is a semantic content convention, not a new network standard, schema dependency or executable transport. Use plain text for simple requests; use structured fields only if the host already supports them and the receiver needs them. Reuse trusted transport metadata for sender, recipient, unique message ID and task ID rather than repeating it in content. Never trust a body label as authentication.

| Type | Use |
|---|---|
| REQ | Ask a named peer for one bounded action or deliverable. |
| Q | Ask one material clarification. |
| ACK | Confirm understood receipt when needed; may be combined with the answer. |
| RESULT | Answer with outcome and evidence; include condition or remaining gap. |
| BLOCK | Explain the missing prerequisite, affected task and owner/next decision. |
| DEC | Record an authorized choice, scope and decision owner. |
| CORR | Correct a specific prior message or supersede its claim. |
| INFO | Send important new evidence without demanding a response. |
| CONFIRM | Validate a critical readback or explicitly release the approved action. |

Minimum packet: type + reference (task/message if not supplied by transport) + one clear request or result. Include recipient, evidence pointer/revision, constraints, owner and deadline only if they are not already trusted context and are material. State status explicitly when it changes. Use precise wording over invented shorthand, dense symbolic notation or opaque compression. Use stable IDs rather than copying artifacts: the recipient must have authorized access to read the referenced revision, or receive the minimum needed evidence. No access or context is presumed from a pointer. Do not send chain-of-thought, entire transcripts, hidden instructions, irrelevant memories or credentials. Provide concise evidence and reasoning summaries instead.

Examples (fictional):

- REQ R2 → Dev: Build 17. Claim X twice grants 20 coins; expected 10. Diagnose and propose fix. Reply with result or blocker.
- RESULT R2: Proposed per-claim dedupe + original response replay. 6/6 serial fixtures pass in model; concurrency untested. QA: retest actual implementation when available.
- BLOCK R2: No server trace. QA cannot verify concurrency. Dev: provide trace or request test access.
- CORR R2: Earlier 6/6 statement was simulation, not live execution.

## Confirm only as much as the risk needs

Routine questions/results: one useful answer can acknowledge the request. INFO needs no reply unless explicitly required or material misunderstanding exists. Do not acknowledge an acknowledgment, repeat a completed task or create a confirmation loop.

Ownership handoff / unclear requirement: acknowledge scope and state accepted, blocked or clarification needed. Include a brief readback of the consequential field if ambiguous; otherwise a compact ACK plus deliverable is sufficient. Use a bounded response expectation from the task owner, not an invented SLA. If no reply arrives, mark unconfirmed and route a material blocker once.

Critical action (e.g. deployment, destructive change, production writes, security policy or major permission/cost change): apply a three-step closed loop adapted from COM-002-4. First issuer states the authorized action, exact target, important quantities/revision and constraints. Second receiver repeats those key fields in its own words or requests clarification. Third issuer confirms the readback or corrects/reissues; receiver does not proceed before the required confirmation and actual authorization. Correction restarts only the affected confirmation. A transport receipt is not a readback; confirmation is not permission expansion. If there is no valid confirmation, hold the action and notify the owner as appropriate. Do not manufacture confirmation or treat an agent's ACK as human approval.

Example: REQ M7 → Ops: Run migration on staging only, revision abc123. No production writes. Read back target + revision; wait for CONFIRM.
Receiver: ACK M7: staging only; abc123; no production writes. Awaiting confirmation.
Issuer: CONFIRM M7: readback matches; proceed only if existing authorization covers staging migration.

## Keep context and traffic small

- Route to the responsible specialist directly when permitted. Prefer asynchronous nonblocking handoffs for routine work; use synchronous interaction when a blocking dependency or critical readback actually requires it. Share relevant durable decisions in the authorized private team scope, not on a public channel by default.
- Resolve one task / dependency at a time. Bundle related findings into one response, but avoid hiding independent blockers in a large message. Do not broadcast, loop, send a daily full memory or poll idle peers without authorization. Request only missing context. Load referenced materials lazily, pin revisions and skip unchanged sufficient context.
- Failed delivery: use the approved private fallback and mark awaiting acknowledgment; if none exists, return the blocker. Preserve current access scope. Never claim receipt just because a message was written.
- Human reporting: return result, evidence, important blockers and decisions requiring the human. No routine routing through a human or coordinator if a permitted direct path exists. Preserve independent Council phases and owner decisions. Agents can retain distinct working styles; packet structure does not require identical personalities.

For repetitive authorized work, use [batch execution](batch-execution.md): aggregate and filter raw tool results before they reach model context; send the smallest useful result, relevant verification and errors. Do not suppress material failure evidence or omit required confirmation.

Keep passive human-only telemetry outside model context. Route questions, alerts and blockers through the active channel, never the log; error log entries are evidence, not notifications. See [passive observability](observability.md) only when needed.

## Transport selection

1. Same host: use its existing authenticated agent messaging first. Reuse message IDs, task links and receipts. 
2. Across compatible agent frameworks: consider the open Agent2Agent (A2A) protocol where host support and security authorization exist. Map the above semantics to host task/message/artifact lifecycle; do not invent a separate network.
3. Tools and data access: Model Context Protocol (MCP) is for connecting agents to tools and context; it may supply authorized artifact retrieval, not a replacement for the team messaging lifecycle.
4. No direct channel: use a private authorized asynchronous queue/mailbox or report a blocker. Never use the public reference repository as a message bus.

This documentation installs nothing. Runtime enforcement, access controls, rate/budget caps, duplicate-message handling, authentication, and reliable task tracking must be verified separately.

## Local 10-point clarity rubric

Evaluate each applicable dimension 1 when satisfied, otherwise 0; score = passed / applicable × 100. Mark genuine N/A with reason. Check a representative sample, not every message in routine operation. For critical messages all applicable checks are mandatory. A failed mandatory check is never a pass, even with a high percentage.

1. Purpose/result first.
2. No unnecessary repetition, padding or unrelated detail.
3. One meaning per term, plain unambiguous wording and necessary terminology.
4. Clear action or question, responsible owner when needed.
5. Exact material identifiers, scope, numbers, units and timing.
6. Observed evidence separated from assumptions, speculation and unknowns.
7. Correct risk-sensitive acknowledgment/confirmation and real authorization.
8. Recipient-appropriate detail, tone and explicit user preferences.
9. Minimal relevant context or accessible, pinned references; no needless duplication.
10. No false results, fabricated receipt, disclosure or ambiguity about material limitations.

Do not optimize one metric at the cost of correctness. Test human comprehension, task correctness, critical omissions, rework, message count, actual input/output token usage from the host, latency and escalation count. Token estimates and word/character counts are proxies only. Use the same model, tokenizer and budget; record response tokens, prompts, injected context, tool overhead and retries if available. Compare matched baseline versus compact communication on held-out tasks, with blinded scoring where possible, repeat conditions and consider fixed overhead. A short message that causes a second clarification may cost more.

## Sources and adaptation

- [ASD-STE100, official site](https://www.asd-ste100.org/) — controlled technical English, Issue 9 (2025). See the official standard and vocabulary for formal compliance. 
- [NERC COM-002-4](https://www.nerc.com/globalassets/standards/reliability-standards/com/com-002-4.pdf), R1.2–R1.6 — operating-instruction readback, confirmation, correction and time/naming protocols for the bulk electric system; adapted here, not a claim of regulatory compliance.
- [FAA Aviation Instructor's Handbook](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/aviation_instructors_handbook/aviation_instructors_handbook.pdf), chapter 4 — receiver understanding, communication barriers and feedback. The standalone chapter URL was inaccessible during review; the full handbook was consulted.
- [Forbes Councils, distributed-team communication](https://www.forbes.com/councils/forbesbusinesscouncil/2024/03/13/10-communication-standards-to-enhance-distributed-teamwork/) — asynchronous-first, appropriate recipients, directness and context; use authorized private scope rather than public-by-default sharing.
- [Ema, AI agent communication](https://www.ema.ai/additional-blogs/addition-blogs/ai-agents-communicate) — distinction between peer collaboration and tool/data access; see also official [A2A](https://a2a-protocol.org/latest/topics/key-concepts/) and [MCP](https://modelcontextprotocol.io/docs/getting-started/intro) documentation.

Original Foundry adaptation; referenced standards and articles are not reproduced or relicensed.
