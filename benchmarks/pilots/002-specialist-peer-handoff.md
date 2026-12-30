# Pilot 002 — assigned specialists and direct peer handoffs

**Date:** 2026-12-30  
**Status:** completed descriptive pilot; no production claims.  
**Environment:** one hosted ChatGPT/Codex team, one coordinator and three separate agent sessions (Product, Development, QA) using the host's actual direct agent messaging. Exact model builds, token counts and elapsed times were not recorded. No code or executable artifacts were published; simulated calculations ran only in memory. Participants were assigned specialists, not personality stereotypes.

## Task and setup

A fictional co-op game opens a door when two distinct players activate separate switches within 2,000 ms inclusive, based on authoritative integer server milliseconds. Only one opening event may occur per round. The legacy handler compares the absolute time difference with a strict less-than threshold and emits an opening event for every qualifying activation, even when the round is already open. Each fixture starts with a fresh round unless specified.

The coordinator provided common task facts separately; agents chose their own working names and tone and performed role-specific work. This was an ordinary open work collaboration with initial separate analysis, not a blinded comparison. The coordinator assigned scope and later evaluated results but did not relay the routine peer messages.

## What happened

| Responsibility | Observed action |
| --- | --- |
| Product | Defined inclusive boundary, distinct players and switches, round ownership and one opening; sent separate direct criteria to QA and Development; both replied directly. Left activation selection, expiration and more-than-two-switch policy open. |
| Development | Proposed inclusive comparison and round-scoped closed-to-open transition; acknowledged Product criteria and QA bug evidence, sent the proposal directly to QA, received and acknowledged its retest. Noted atomicity and idempotent delivery requirements. |
| QA | Calculated initial expected/legacy behavior, identified the masked duplicate bug, directly sent Development the finding, received its response, ran a nine-fixture serialized in-memory replay and sent back the actual results. Confirmed Product criteria directly. |
| Role control | Development proposed a future reliability/event-delivery specialization trial with a limited checklist. The coordinator deferred it; Development acknowledged and reported continuing only its assigned role, with no extra work. |

Actual reciprocal messages were observed or corroborated by sender and recipient reports on all three specialist links (Product–QA, Product–Development, QA–Development). No human/coordinator relay of those routine messages was used. This does not establish general reliability or independently audit host authentication. Total messaging count and latency were not measured.

## Nine-case model replay

The cases below are reproducible representative inputs used by the coordinator to cross-check the QA-reported vector. A and B are distinct players, L and R distinct switches, times integer server ms. Each qualifying activation can match an earlier event in the same round. The legacy model uses strict < 2,000; inclusive-only changes just the boundary; combined adds a round-local opening guard to inclusive comparison. Counts represent logical opening events in a **serialized** model, not live game execution or event-bus delivery.

| Scenario | Activation sequence | Expected | Legacy | Inclusive only | Combined |
| --- | --- | ---: | ---: | ---: | ---: |
| 1999 | A L @ 1000; B R @ 2999 | 1 | 1 | 1 | 1 |
| 2000 | A L @ 1000; B R @ 3000 | 1 | 0 | 1 | 1 |
| 2001 | A L @ 1000; B R @ 3001 | 0 | 0 | 0 | 0 |
| same player | A L @ 1000; A R @ 1200 | 0 | 0 | 0 | 0 |
| same switch | A L @ 1000; B L @ 1500 | 0 | 0 | 0 | 0 |
| duplicate boundary | A L @ 1000; B R @ 2999; B R @ 3000 | 1 | 1 | 2 | 1 |
| duplicate interior | A L @ 1000; B R @ 2998; B R @ 2999 | 1 | 2 | 2 | 1 |
| same timestamp repeated (serial) | A L @ 1000; B R @ 2999; B R @ 2999; B R @ 2999 | 1 | 3 | 3 | 1 |
| fresh round | round 1: A L @ 1000; round 1: B R @ 2999; round 2: A L @ 4000; round 2: B R @ 5999 | 2 | 2 | 2 | 2 |
| Correct scenarios | Out of 9 | 9 | 6 | 6 | 9 |

QA independently reported these same output vectors after a temporary in-memory semantic replay; the coordinator performed a second in-memory calculation and reproduced the counts. An inclusive-only fix corrects the boundary failure but unmasks a duplicate at exactly 2,000 ms. QA added an interior duplicate case to isolate the second defect and checked repeated serialized activation and fresh round isolation. The changed behavior therefore fixes two separate bugs in the model.

## Interpretation and limits

- Demonstrated here: assigned roles delivered distinct useful outputs; actual direct communication with acknowledgments; one deferred elective role request respected; nine serialized synthetic fixtures passed combined behavior.
- Not demonstrated: production game implementation, actual simultaneous transition safety, crash recovery, stale round rejection, durable exactly-once delivery, real transport failure/fallback, hostile permission probes, phase isolation or long-run loop prevention. The round-scoped transition must be atomic in real concurrent code; event record creation should be coupled to the transition or made idempotent by round key. Do not assert those properties from a serial test.
- No comparison against a matched coordinator-relay condition or plain non-Foundry agents; no causal claim that Foundry improved performance, saved tokens or produced more diverse personalities. Results are one bounded descriptive case, not statistical evidence. 
- This example is fictional; no private user, conversation, employer, credential or project details are included.

## Next test

Follow the [host-independent peer collaboration instructions](../../integration/peer-collaboration.md) in an authorized private test workspace. Run the same fixture with a coordinator relay and then with direct messaging, fixing input, model, time and resource budget. Repeat with independent fresh teams and randomized conditions. Track message counts, actual tokens, elapsed time, correctness, rework and number of coordinator relays. Separately run unavailable-recipient, duplicate-message, phase and permission-denial simulations using synthetic records. Verify concurrency, live integration and crash-failure handling before deployment.
