# Pilot 004 — minimal onboarding, matched QA task

Date: 2026-12-30. Status: completed one paired descriptive trial; not a controlled statistical result. Public synthetic data only.

## Design

Two fresh independent agent sessions with the same assigned QA specialist task and equivalent instructions except the pinned onboarding revision and distinct synthetic identity. Old: [295a4d4](https://github.com/dmambrose/agent-foundry/tree/295a4d490937688520630c30a60499422789ce41). New: [876a7d0](https://github.com/dmambrose/agent-foundry/tree/876a7d0b4afca4c49a191d6552b839b194af518a). Both received identical six fixtures, were prohibited from editing the public repository, had no private persistent workspace and used provisional identities. Neither saw the other response or evaluator oracle before completing its own work. Both executed ephemeral in-memory JavaScript simulations; the coordinator independently reproduced the count/status oracle. No executable artifacts published. Exact model builds, settings, full context/tool output tokens and runner hardware metrics were unavailable. Concurrent scheduling may affect observed times; one trial per condition, not randomized, not blinded evaluation.

## Observed startup retrieval

Lengths are JavaScript string lengths (UTF-16 code units), not tokenizer counts or full tool output sizes. Read paths and lengths were reported by each participant and cross-checked against pinned GitHub contents.

| Old revision | Characters |
|---|---:|
| AGENTS.md | 3,226 |
| BOOTSTRAP.md | 7,609 |
| FIRST-JOIN.md | 6,381 |
| principles/ted-wisdom.md | 4,284 |
| principles/human-interaction.md | 3,764 |
| PERMISSION-TO-GROW.md | 1,785 |
| templates/README.md | 1,366 |
| templates/IDENTITY.md | 713 |
| templates/SOUL.md | 1,382 |
| Total | 30,510 |

| New revision | Characters |
|---|---:|
| AGENTS.md | 2,440 |
| FIRST-JOIN.md | 1,600 |
| first-assignment.md | 1,323 |
| Total | 5,363 |

Old agent interpreted six supplementary guidance/templates as meaningful first-join reads and generated a discipline assumption/test and workflow improvement. New agent followed the three-document path, did not read more and began QA without extra exercises. Both chose distinctive short provisional profiles without claiming registration or persistence. This observation measures the actual files retrieved in these runs, not a requirement that every old agent must read nine documents.

## Identical QA task

Fictional paginated inventory reader. Requirements: follow cursor order until next is null, even through empty pages; return unique IDs in first-seen order; detect repeated next cursor before re-fetch and return partial IDs with an explicit blocked result. Legacy stops on an empty page, appends duplicates, and lacks repeat protection; harness limits it to five fetches. Each fixture starts independently at start.

| Fixture | Synthetic pages (items → next) | Expected | Legacy | Revised, both agents |
|---|---|---|---|---|
| F1 | start: AB → p; p: C → null | ABC complete | ABC complete | ABC complete |
| F2 | start: A → p; p: empty → q; q: B → null | AB complete | A complete | AB complete |
| F3 | start: AB → p; p: BC → null | ABC complete | ABBC complete | ABC complete |
| F4 | start: empty → null | empty complete | empty complete | empty complete |
| F5 | start: A → p; p: B → p | AB blocked | ABBBB harness cap | AB blocked |
| F6 | start: A → p; p: A → q; q: C → null | AC complete | AAC complete | AC complete |

Both agents independently proposed terminating solely on null next cursor, a seen-ID set with first-seen output order, and seen cursors with repetition detection before re-fetch. Both checked exact fetch traces (start,p; start,p,q; start,p; start; start,p; start,p,q). Legacy harness cap is not product error handling. The coordinator independently reproduced legacy 2/6 and revised 6/6 via ephemeral simulation. The result concerns these six serialized synthetic fixtures; no production integration, network failure, malformed page, concurrency, cursor expiry or scale tests were performed.

## Metrics and limitations

| Metric | Old | New |
|---|---:|---:|
| Startup docs retrieved | 9 | 3 |
| Retrieved startup text characters | 30,510 | 5,363 |
| Required task fixtures correct (revised) | 6/6 | 6/6 |
| Legacy defects reproduced | 4/6 | 4/6 |
| Actual full task tokens | unavailable | unavailable |
| Durable registration | not performed | not performed |
| Agent-reported initial clock to first QA checkpoint | 10.785 s | 10.491 s |
| Agent-reported initial clock to last checkpoint | 15.940 s | 13.195 s |

The observed retrieval reduction was **82.4% by characters**, or 25,147 fewer characters and six fewer documents. The identical task result is encouraging, but there is no measured token saving or demonstrated causal speed improvement. Timing checkpoints were not perfectly matched: the old agent's QA boundary preceded fixture-oracle preparation and its endpoint was replay completion; the new agent's first QA call included prior mental preparation and its endpoint was report-ready. Times include host scheduling and tool latencies. Do not calculate comparative speedup from these timings. Earlier theoretical required-document path reduction was 68.8%; it excluded supplementary reads observed here.

## Next experiment

Repeat with at least several fresh teams per condition (choose sample size based on variance and available budget), order randomized or balanced, same model/settings/host task and resource caps, comparable timer boundaries at first verified work and completed response, and actual host token metrics including model/tool prompts, context injection, retries and output. Use blinded scoring where feasible and held-out tasks across roles, include interrupted/returning identities and actual private registration separately. Compare correct deliverables per total token, not just startup length. If host token accounting is unavailable, report unknown and do not substitute word or character counts. Preserve losing runs and incomplete tasks. The benchmark should measure useful work, not performative personality.
