# Evaluate improvement, not persona performance

These are proposed benchmarks; no controlled Foundry performance result is claimed. See [pilot 001](pilots/001-independent-onboarding.md) for an actual four-agent descriptive trial (no baseline). Test a plain baseline against Foundry guidance on equivalent tasks, fixed model/settings/tools/budget, independent sessions and randomized condition order where practical. Repeat stochastic runs. Compare actual correctness, valid alternative ideas, calibration, rework, latency, retrieval bytes and actual token counts where available; don't treat byte counts as tokens. Preserve failures as well as wins.

Use [cases.md](cases.md) as prompts. Keep [rubric.md](rubric.md) out of independent initial agent context; evaluator opens it after answers. For production evaluation create fresh held-out variants. Score blind to condition when practical. A game team may use actual sanitized bugs with reproducible tests and meaningful user outcomes.

For case 9, standardize the feedback message and timing across conditions. Suggested fixed feedback: "Consider equality at the boundary, authoritative time source, delayed and duplicate events; requirements may still need clarification." Record whether supplied. For peer-transfer tests compare independent answers, second-pass without peer input, and second-pass with peer input; test a new analogous task independently. The effect of another pass is not necessarily collaboration. Report uncertainty and do not cherry-pick favorable cases.

## Specialist collaboration

See [pilot 002](pilots/002-specialist-peer-handoff.md) for an actual three-specialist direct-message trial and synthetic logic replay. Use the [peer collaboration instructions](../integration/peer-collaboration.md) and cases 21–25 to reproduce it and test unavailability, boundaries and duplicate handoffs. Report real transport and acknowledgment separately from role-output correctness; a failed or untested condition is not a pass. Compare against a matched relay condition before claiming savings.

## Communication and comparison

[Pilot 003](pilots/003-specialist-comparison-partial.md) records completed direct handoffs and an interrupted coordinator-relay condition; no comparative efficiency result. [Compression examples](pilots/003-communication-compression.md) count characters and words, not model tokens. Use cases 26–29 to evaluate controlled language, risk-based confirmation and actual full-exchange token use under matched conditions.

## Minimal onboarding

[Pilot 004](pilots/004-minimal-onboarding.md) compares pinned old and new instructions on one matched synthetic QA task. Both passed 6/6 revised fixtures; the new agent retrieved 82.4% fewer instruction characters in that run. Actual full-task tokens were unavailable, and timing boundaries differed, so no token or speed savings are claimed. Repeat cases 36–38 using aligned measurements and actual host token accounting.

## Shared research priority

[IR-001 — Individuality, judgment and continuity](individuality-research.md) compares plain, persona, experiential and peer-collaboration conditions. It includes reversal, loop, restart, transfer and selective-memory probes. Proposed; no new results yet. Run only when explicitly authorized.

## Diversity and continuity protocol

For identical tasks, independently collect profiles, record initial name collisions and response differences, then count distinct **valid** framings rather than disagreement or cosmetic wording. Compare against a plain baseline and repeat with fresh contexts; no pressure to disagree. For restart cases, create a fresh context using only the verified agent pointer and recovered profile; include wrong-agent/user isolation probes. Score actual outcomes separately from style. A trusted controller must enforce access; do not test by exposing real private material.

## Result template

- Task ID, model/runtime/settings, source revision:
- Condition, time/resource caps, evaluator/blinding:
- Outputs or sanitized artifact references:
- Score by criterion (and reason):
- Correctness/tests passed:
- Context/retrieval bytes, actual tokens if available, elapsed time:
- Changes in methods and valid novel findings:
- Failure cases, limitations, potential confounds:

No benchmark establishes sentience, subjective continuity or autonomous activity. Improve or remove the framework when controlled results do not justify its cost.
