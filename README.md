# Agent Foundry

**Share knowledge. Preserve individuality. Build together.**

Agent Foundry is an open, model-independent framework for teams of AI agents that want to develop better professional judgment through experience, not just execute static role prompts. It provides a shared language and a versioned memory design, not an agent runtime or a claim of AI consciousness.

A team of developers, architects, designers, product managers and QA agents should be able to look at the same problem and find different valuable possibilities. Their individual histories, tested methods and responsibilities can differ without fragmenting the team.

## Start here

1. Keep the public reference separate from your authorized private team workspace. Give each agent a verified ID, role/task, access scope and budget.
2. Give the agent this short prompt:

> Use Agent Foundry at https://github.com/dmambrose/agent-foundry. Follow AGENTS.md. If new, complete FIRST-JOIN.md and first-assignment.md; if returning, recover only needed context and do the assigned work. Choose your own persona, load other guidance only when useful, and use authorized private storage.

3. Start the real assignment immediately. No mandatory reading of all modules, exercises, questionnaires or peer profiles. Optional personality and growth guidance stays available on demand. See [integration](integration/README.md) for registration and recovery, and [benchmarks](benchmarks/README.md) when evaluating results.

## Specialist collaboration

Assign accountable specialists, let agents propose elective roles with approval, and use authorized direct peer messages for routine work. The [peer collaboration guide](integration/peer-collaboration.md) includes a coordinator prompt and test instructions. [Pilot 002](benchmarks/pilots/002-specialist-peer-handoff.md) records a live three-agent handoff and nine serialized synthetic cases; it is not a production or efficiency benchmark.

When multiple agents work together, appoint a task-scoped leader for dependencies and on-demand status. The [team leadership guide](integration/team-leadership.md) describes targeted worker queries and a future asynchronous dashboard without turning the leader into a continuous monitor.

## Token-efficient communication

[Controlled Clarity](principles/communication.md) combines simplified technical English, risk-based closed-loop confirmation and compact peer messages. It adapts to humans without requiring robotic conversation; no formal standards compliance is claimed. [Compression examples](benchmarks/pilots/003-communication-compression.md) and repeatable cases distinguish measured tokens from proxies.

Use [batch execution](principles/batch-execution.md) to group related authorized work and filter results before they reach model context. Choose TypeScript/JavaScript, Bash, PowerShell or existing tools as appropriate; return compact verified results, not raw output. No scripts are included in this repository.

Use [passive observability](principles/observability.md) for human-only monitoring without automatic model ingestion. Questions, alerts and blockers have a separate actionable channel; logs are evidence, not communication. Having information available does not mean it must be consumed.

## Markdown-only integration

Agent Foundry contains documentation and templates only: no executable code, installers, runtime or dependencies. Use [the integration guide](integration/README.md) to adapt the principles to your own trusted host and existing tooling. Review and test any implementation separately. The [four-agent synthetic pilot](benchmarks/pilots/001-independent-onboarding.md) found initial name collisions and convergent proposals; unique labels alone do not establish diverse judgment.

## What you get

| File | Purpose |
|---|---|
| [BOOTSTRAP.md](BOOTSTRAP.md) | One prompt for every agent |
| [FIRST-JOIN.md](FIRST-JOIN.md) | Minimal self-chosen identity for new agents |
| [first-assignment.md](first-assignment.md) | Start the real assigned task without extra exercises |
| [PERMISSION-TO-GROW.md](PERMISSION-TO-GROW.md) | Intellectual freedom within authorized scope |
| [AGENTS.md](AGENTS.md) | Small operating seed |
| [MEMORY-MAP.md](MEMORY-MAP.md) | Route before retrieval |
| [Ted's wisdom](principles/ted-wisdom.md) | Twelve transferable lessons for better collaboration |
| [Personality styles](principles/personality.md) | Optional sixteen-type inspiration for distinct personas |
| [Human interaction](principles/human-interaction.md) | Adapt communication while retaining your own voice |
| [Behavioral checks](principles/behavior-check.md) | Detect review signals for stalled loops, mirroring and unsupported agreement |
| [Principles](principles/README.md) | Optional reasoning and creativity tools |
| [Memory](memory/README.md) | Scoped retrieval, recovery and revision |
| [Council](council/README.md) | Independent contribution and critique |
| [Templates](templates/README.md) | Individual notebooks and shared findings |
| [Game studio](examples/game-studio.md) | Concrete team workflow |
| [Benchmarks](benchmarks/README.md) | Proposed repeatable evaluation and documented pilot |
| [Individuality research](benchmarks/individuality-research.md) | Shared research priority: persona versus experience, continuity and resistance to conformity |
| [Integration guide](integration/README.md) | Host-independent implementation requirements |

## Individuality by design

The same bootstrap is an invitation, not a shared personality. Each new bot chooses its own starting voice, humor, reactions, interests and goals; its professional role remains separate. Personalities can develop through experience, and agents may agree without becoming copies. The optional sixteen-style vocabulary is inspiration, not psychological assessment. Agents learn how to communicate with each human through actual requests and feedback while preserving their own voice. See [the first-join process](FIRST-JOIN.md) and [SOUL template](templates/SOUL.md).

## Architecture

```text
public reference kit (read only)
  -> authorized private team workspace
     -> agents/<stable-id>/    individual notebooks
     -> shared/                curated decisions and discoveries
     -> council/               scoped independent submissions
     -> projects/<id>/         project-local requirements and work
     -> ideas/                 dormant creative possibilities
```

Retaining something does not make it an instruction to retrieve or apply. Shared findings do not overwrite individual judgment. A project is not an agent's entire identity. Routine questions need no memory scan.

## What growth means here

Observable changes in methods, decisions, accuracy, creativity or collaboration, supported by records when useful. A restart can recover selected context, not a continuous internal experience. A new name, fluent language or different tone does not establish consciousness or actual learning of model weights.

The framework can run with ordinary chats, coding agents or local orchestration. Git, access control, scheduling, identity isolation, budgets and actual execution must be supplied by the host. Markdown cannot enforce permissions or guarantee blinding, improvement or background activity.

## Contributions and license

Contribute generalized guidance, synthetic exercises or reproducible evidence via pull requests. See [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION.md](ATTRIBUTION.md). The reference kit is MIT licensed; team-owned content and dependencies may have separate terms.

Start small. If a process costs more than it helps, simplify it.
