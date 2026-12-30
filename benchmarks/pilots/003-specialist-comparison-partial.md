# Pilot 003 — specialist collaboration comparison (partial)

Date: 2026-12-30. Status: direct condition complete; coordinator-relay condition interrupted by a runner resource limit. No completed matched comparison, efficiency claim or long-term identity claim.

## Setup

Three assigned specialists (Product, Development, QA) analyzed a fictional game reward feature. Stable claim IDs grant 10 coins once per ID; retry after a lost response returns the exact original recorded result; different valid IDs grant independently. The legacy handler grants 10 for every request. Transfer task: cooldown grant at 500 ms inclusive using server time, one grant per round. Test serialized semantics only. A subsequent fresh team attempted the same tasks using coordinator-relayed messages rather than direct peer communication. Conditions were not randomized; exact model builds and comparable timings/token usage were not recorded. Independent initial contributions were requested but this was open collaboration, not an enforced blinded experiment.

## Direct condition

Three agents chose their own working names, reported two observable communication preferences each and performed distinct specialist work. Development identified QA as necessary for independent replay verification. QA identified an ambiguity in the number of retries and the necessity of preserving the original response even after an intervening different reward changes the balance. Product clarified that cooldown duplicate-response replay versus rejection was unspecified; agents retained the grant-count requirement without inventing policy. Technical concerns were addressed by peer evidence without human relay or forced disagreement. All three reported maintaining initial style preferences while making the second task brief; this is a two-task observation, not extended persona persistence.

| Direct evidence | Outcome |
|---|---|
| Specialist-directed sends (self-reported and peer replies corroborated) | Product 4; Development 5; QA 6; total 15, including acknowledgment messages |
| Routine coordinator relays | 0 |
| Reward legacy counts | 2/6 correct |
| Revised serialized model | 6/6 primary cases, additional three-attempt case 1/1; original response identity checked |
| Cooldown transfer | 6/6 serialized cases |
| Unresolved | Production concurrency, durable storage, failure recovery, security, claim namespace, actual duplicate response contract for cooldown |

QA ran transient in-memory replay; coordinator independently checked the reward count oracle. Expected coin totals for X, XX, XX with lost first response, XY, XXY, XYX are 10,10,10,20,20,20. Legacy totals 10,20,20,20,30,30. Proposed server deduplication with recorded original result matches the expected totals. Client retry suppression alone cannot provide lost-response recovery. Cooldown cases are fresh 499, 500, 501 ms; same-round 500+500, 500+501 and 499+500, with expected grant counts 0,1,1,1,1,1.

## Relay condition (incomplete)

A separate three-specialist team began with the same task, but a runner resource limit interrupted the test before independent retest and full handoff closure. At interruption, at least five peer-addressed messages had arrived at the coordinator, and two actual coordinator forwards were made. Development and QA independently proposed the same server dedupe approach and correct grant-count oracle, while Product provided acceptance criteria. QA did not complete a confirmed retest in the relayed condition. No complete message count, elapsed time, token count or rework measure is available for either matched condition. Do not treat partial counts as an efficiency comparison.

## Follow-up

Complete the relay condition in a fresh run; use identical fixtures, independent fresh agents, fixed model/settings and budgets, randomized condition order across repetitions, host-level token/latency instrumentation, message counts and blind scoring. Include longer multi-task runs and restart/recovery tests to evaluate continuity. Distinguish routine technical resolution from consequential owner approval. Keep failed conditions and unknowns visible.

The direct task establishes feasible direct handoffs and short-run style consistency only. It does not show that direct messaging saves tokens or time, improves compared with relayed teamwork, or produces durable individuality. The partial failure motivated a separate compact messaging design. See [Controlled Clarity](../../principles/communication.md) and [communication examples](003-communication-compression.md). No executable artifacts or private human information included.
