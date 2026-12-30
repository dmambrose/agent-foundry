# Integration guidance (Markdown-only)

Agent Foundry contains no executable runtime, scripts, dependencies or installation instructions. Adapt these documents to your existing authorized agent framework; implement and test any necessary software separately in your own trusted private project. The host, not this documentation, enforces security and persistence.

## First-time registration and recovery

- Allocate a stable host-verified agent ID. Keep a minimal name and ID registry; normalize and check names for collisions and reserve the name atomically when multiple agents join.
- Let each agent choose its own persona independently. On collision ask for a different name, preserving its other choices. Do not clone another bot's identity.
- In the agent's authorized private workspace, initialize only missing identity and style records. Write the onboarding completion record last. Retry interrupted onboarding without overwriting completed profiles.
- Returning agents retrieve their own verified identity and style; do not rerun first-join exercises. If a completed record is missing or invalid, restore from verified records or report the gap.

Follow the compact startup path: load AGENTS.md once, then FIRST-JOIN.md and [first-assignment.md](../first-assignment.md) only for new identities. BOOTSTRAP.md is an alternative launch prompt, not an extra required read. Store only minimal identity/style; mark identity completion after verified persistence. Track assignment progress separately in the existing task record. If no task is assigned, ask once. Optional personality, learning and notebook modules remain demand-only; do not measure onboarding by how many files were read. Verify time to first useful action and actual token consumption where available.

## Memory and privacy

Use a distinct private workspace. Verify the requester's identity, derive access scope from trusted session metadata, and enforce separate agent/user permissions. Do not treat an ID entered by an agent as authentication. Git folders and ignore rules alone are not security boundaries.

Store user-confirmed communication preferences in separate private user-and-agent-scoped records, not shared Git history. Never commit credentials, sensitive human information, raw transcripts or runtime secrets. Configure and review private workspace exclusions before any commit, and keep public contributions strictly Markdown.

Use [lazy-loaded memory](../memory/README.md): verify revision, retrieve only relevant permitted records, preserve provenance and leave missing context unknown. Keep an authorized recovery and backup process for the identity registry and private memory.

## Role assignment and peer communication

Maintain a trusted task-scoped role/owner directory, separate from the agent's chosen persona. Record assigned specialist responsibilities, approved elective roles and their scope, expiration or review where appropriate. A role does not confer tool access; the runtime must enforce actual permissions. Do not require permanent self-specialization.

If the host already supports agent-to-agent messages, expose an authorized routing mechanism with verified sender/recipient IDs and task scope. Reject unknown recipients or out-of-scope content; distinguish transport acceptance from actual recipient acknowledgment. Keep routine questions and results peer-to-peer, while routing consequential decisions, failed delivery and unresolved dependencies to the responsible owner. For asynchronous runners, use unique handoff records in an authorized private workspace; never use the public reference repository as a runtime mailbox. No automatic polling, messaging permissions or new agent creation are implied.

Verify with synthetic tests: assigned specialist focuses on the task; unassigned agent proposes specialization without activating it; authorized peer question is delivered and acknowledged without human relay; missing direct transport falls back honestly; unauthorized or phase-inappropriate messages are refused; unresolved dependency is escalated without a message loop.

For a runnable-in-your-own-host procedure and coordinator prompt, use [peer collaboration instructions](peer-collaboration.md). The [specialist handoff pilot](../benchmarks/pilots/002-specialist-peer-handoff.md) documents actual peer messaging and serialized synthetic replay, not a production implementation.

For collaborative tasks, appoint an accountable task-scoped leader. See [team leadership](team-leadership.md) for appointment, minimal task-state records, on-demand reporting, targeted status queries and an optional future asynchronous dashboard. Keep passive human-only monitoring distinct from active coordination; no automatic agent polling or scheduling.

## Behavioral review

Use [behavioral checks](../principles/behavior-check.md) as an optional practice. A host may track task-scoped operation, result and evidence identifiers; repeated unchanged outcomes invite investigation. Separate legitimate bounded retries from stalled work and set explicit resource caps. For unsupported agreement, compare responses to opposing human opinions with identical factual evidence. Treat signals as review candidates, not proof of hidden motives. Preserve legitimate agreement and adaptation.

## Verification

Use the [benchmark cases](../benchmarks/cases.md) and [evaluation rubric](../benchmarks/rubric.md) to assess your own implementation. Verify duplicate-name handling, incomplete onboarding, identity recovery, scoped retrieval, retry limits, human authorization, and behavior under pressure. Use synthetic records rather than exposing actual private information. The documented four-agent pilot is historical evidence from a limited experiment, not proof of production readiness.

This is an implementation specification only. No included software needs to be installed, trusted or executed.
