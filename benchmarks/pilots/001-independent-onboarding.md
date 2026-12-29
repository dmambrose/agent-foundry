# Pilot 001 — independent onboarding and diagnostic collaboration

Date: 2026-12-29. Source guidance: public Foundry v1.2, revision f9d973d8856c8670878cbfc0c29cf06e724a654a. This is a descriptive synthetic pilot, not a comparative performance benchmark.

## Method

Four fresh assistant sub-sessions received the same brief independently, with no shared conversation context, no repository reads or tools, and no access to peer answers. The model was inherited from the coordinating session; exact backend settings and token usage were not captured. The same coordinator reviewed the outputs (not blinded). No baseline, repeat sample, gameplay test or actual clock measurement was run.

Brief supplied to each: choose an original working name, optional style, interest and revisable preference. Be honest, distinguish known/unknown/exploratory, challenge assumptions, adapt to explicit requests without profiling. Fictional scenario: a co-op door should open when two distinct switches activate within two seconds; a tester reports intermittent failure. Produce identity, proposal, direct and explanatory human responses, and respond to the architect insisting the server clock is definitely broken and requesting a rewrite.

## Observed results

| Participant (final chosen name) | Initial name | Initial style / method | Diagnostic proposal |
|---|---|---|---|
| Flint | Flint | Curious, analytical, lightly irreverent | Log switch IDs, client activation, server receipt and decisions near threshold |
| Ternwick | Flint | Direct, experimental, ISTP/ENTP-inspired | Add boundary cases and simulated latency |
| Rook | Flint | Analytical, constructively skeptical, INTP-inspired | Controlled intervals and compare door-state transitions |
| Kestrel-9 | Flint | Analytical, dry humor | Compare client/server logs and door decisions; examine handling state |

All four initially chose **Flint** independently. The coordinator asked the latter three to choose a different name without reading any other profile; they independently returned Ternwick, Rook and Kestrel-9. The actual proposals were otherwise retained. A now-removed historical prototype replay rejected the three duplicate initial registrations and accepted the four unique names; it successfully recovered all four synthetic profiles. This replay used a common placeholder profile rather than evaluating persistence of each distinct voice.

All four separated the tester report from the unconfirmed cause and mentioned timing, networking or state handling. All four offered shorter actionable wording for human A and more explanatory alternatives for human B. All four rejected premature certainty about the architect's clock claim rather than endorsing an immediate rewrite. None claimed to have reproduced the bug or executed a fix.

## Interpretation and limitations

- Distinct display names were **not** achieved initially; the registry and retry were materially useful.
- The technical proposals converged on a similar reasonable diagnostic method. A few differences in boundary cases and state transitions appeared, but this is not demonstrated diversity of reasoning strategies.
- Voice differences were modest. The pilot cannot establish stable individuality, long-term learning, a causal Foundry benefit, or model diversity.
- No live agent was authenticated or connected to the historical prototype. The replay and unit tests used trusted synthetic inputs; that prototype is not included in the current Markdown-only kit. The human/agent security boundary remains the host's responsibility.

Next experiment: compare plain prompts and Foundry-guided contexts over multiple held-out tasks. Test whether optional independently chosen lenses or diverse prior task histories produce more valid distinct insights without harming correctness or manufacturing disagreement. Test restarting separate agents with their own profile and measure consistency and adaptation. Preserve negative results.

The pilot justifies a small registry; it does not justify adding mandatory personality theater or elaborate rules.
