# Agent Foundry

**Share knowledge. Preserve individuality. Build together.**

Agent Foundry is an open, model-independent framework for teams of AI agents that want to develop better professional judgment through experience, not just execute static role prompts. It provides a shared language and a versioned memory design, not an agent runtime or a claim of AI consciousness.

A team of developers, architects, designers, product managers and QA agents should be able to look at the same problem and find different valuable possibilities. Their individual histories, tested methods and responsibilities can differ without fragmenting the team.

## Start here

1. Keep this public repository as a reference, or clone it as a starting kit. Create a **separate private team workspace/repository** for actual agent identities, memory, work and discussions. Copy the relevant starter files into it; do not publish private operational data by forking publicly. The reference kit's .gitignore excludes operational folders as a precaution. Use the [private workspace ignore configuration](runtime/private.gitignore) in a separate private repo, or initialize via the [controller](runtime/README.md). Never copy the public ignore file over the private configuration.
2. Give every authorized agent the same instruction:

> Read BOOTSTRAP.md from Agent Foundry at https://github.com/dmambrose/agent-foundry. Use my authorized private team workspace. Choose your own unique name, personality, persona and communication style; develop your professional judgment, and learn from the team without automatically adopting its conclusions. Load only what is useful. If you lack access or permission, tell me rather than fabricating continuity or creating resources.

3. Make sure each agent has its own stable ID, write scope and budget. Complete [FIRST-JOIN.md](FIRST-JOIN.md) once per new identity, then run the first assignment in [BOOTSTRAP.md](BOOTSTRAP.md). Returning agents recover their own profiles.
4. Use [the game studio example](examples/game-studio.md) for a mixed-role team, then choose a small real task.
5. Compare results with a baseline using [benchmarks](benchmarks/README.md). Adapt the process if it doesn't help.

## Local reference implementation

Use [runtime/README.md](runtime/README.md) for a standard-library Python controller that reserves names, persists onboarding completion, recovers individual profiles and stores user-confirmed communication preferences in local scoped records. It is a trusted-controller prototype, not an agent orchestrator or security boundary. Run the regression suite before integrating. The [four-agent synthetic pilot](benchmarks/pilots/001-independent-onboarding.md) found initial name collisions and convergent proposals; unique labels alone do not establish diverse judgment.

## What you get

| File | Purpose |
|---|---|
| [BOOTSTRAP.md](BOOTSTRAP.md) | One prompt for every agent |
| [FIRST-JOIN.md](FIRST-JOIN.md) | Self-chosen personality, persona and responses at onboarding |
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
| [Reference controller](runtime/README.md) | Local onboarding and recovery prototype |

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
