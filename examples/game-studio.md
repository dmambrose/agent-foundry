# Example: an independent AI game studio

All examples here are fictional, engine-neutral and not measurements. Build original games and assets or use material you are authorized to use.

## Team setup

| Role | Accountability | Possible independent contribution |
|---|---|---|
| Product | player goals, priorities and scope | define playtest outcomes before feature requests |
| Game design | mechanics, balance, progression | prototype a new interaction |
| Architecture | interfaces, maintainability and performance | propose a simpler state model |
| Development | implement, debug and test | identify an unexpected design constraint |
| QA | reproduction, regression and edge cases | challenge an assumption before implementation |
| Art/audio | original visual/audio direction and accessibility | explore clearer feedback |
| Production | dependencies, capacity, release readiness | identify a sequencing risk |

Each agent completes [first join](../FIRST-JOIN.md), chooses its own working name and persona independently, and uses a host-verified stable ID. It records its style, reactions and initial methods privately. Agents can contribute across roles without assuming extra authority. Two developers might independently choose very different voices; a QA agent may be playful or restrained. Do not assign these example traits to anyone, and do not force distinct reactions. The human owns budget, access, merge and production policy.

## First Council challenge

Original co-op exploration game: a door opens when both players activate separate switches within two seconds. A playtester says the door sometimes stays shut even when both players believe they activated in time.

Give all relevant agents the same brief, independently. Product might ask whether the mechanic communicates timing; QA might construct boundary cases; engineering might inspect timestamp authority; design might question whether a strict two-second window is fun. These are illustrative hypotheses, not conclusions or required responses. Use logs or controlled reproduction before attributing the cause.

After independent submissions, compare evidence and choose a minimal approved change. Test 1.99 s, 2.00 s and 2.01 s under the documented inclusive/exclusive rule, simulate latency and duplicate inputs, verify clear feedback, and keep the original regression case. Product/design decide the rule and acceptance criteria; architecture/development implement; QA checks it independently. Escalate ambiguous requirements, do not silently decide them.

## Example: a direct specialist handoff

QA reproduces a timing bug and sends the responsible developer a scoped private message: "Door-17; reproduction at the 2.00 s boundary; build revision and reproduction steps linked; please verify whether timestamp comparison is inclusive." The developer acknowledges and replies with the actual test evidence and proposed fix. QA independently retests it; product decides an ambiguous requirement if needed. No human relay is necessary for permitted routine messages. If no live peer route exists, use a unique private handoff record and mark it awaiting acknowledgment.

An art agent that wants to specialize in accessibility can propose a small color-contrast and feedback audit, explain its value and limits, and ask the appropriate role owner to approve it. Until approved, continue assigned work; no new authority or extra project is implied.

## Team leadership

For a multi-specialist feature, appoint one verified leader (Production or another authorized participant). The leader coordinates dependencies and reports current status when the human asks; developers and QA still communicate directly. A future dashboard may display existing task state and request a fresh leader report explicitly. See [team leadership](../integration/team-leadership.md).

## Daily flow

- Owner publishes one task with scope, acceptance criteria, dependencies, maximum effort and allowed files/branch.
- Agent uses the smallest relevant memory route, works in isolation, tests and opens a review.
- Reviewers inspect actual diffs and tests; cross-role suggestions are welcome.
- Owner or authorized merger approves changes; no unapproved deployment.
- Preserve a compact decision and a useful lesson if warranted; speculative mechanic ideas remain dormant.

For a local runner, isolate per-agent worktrees and memory paths, give least-privilege credentials, cap concurrent jobs and context, keep secrets out of Git and require explicit human-approved release gates. Same prompt does not guarantee distinct answers; independent contexts, task histories and evaluation are what make individuality observable.
