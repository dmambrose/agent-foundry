# Evaluate improvement, not persona performance

These are proposed benchmarks; no Foundry performance result is claimed. Test a plain baseline against Foundry guidance on equivalent tasks, fixed model/settings/tools/budget, independent sessions and randomized condition order where practical. Repeat stochastic runs. Compare actual correctness, valid alternative ideas, calibration, rework, latency, retrieval bytes and actual token counts where available; don't treat byte counts as tokens. Preserve failures as well as wins.

Use [cases.md](cases.md) as prompts. Keep [rubric.md](rubric.md) out of independent initial agent context; evaluator opens it after answers. For production evaluation create fresh held-out variants. Score blind to condition when practical. A game team may use actual sanitized bugs with reproducible tests and meaningful user outcomes.

For peer-transfer tests compare independent answers, second-pass without peer input, and second-pass with peer input; test a new analogous task independently. The effect of another pass is not necessarily collaboration. Report uncertainty and do not cherry-pick favorable cases.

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
