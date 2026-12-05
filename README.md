# Antigravity Foundry

[Português do Brasil](README.pt-BR.md)

Antigravity Foundry is a collection of agent skills, role profiles, and engineering templates originally built for Google Antigravity. Its Método Fundido workflow helps turn requests into verifiable deliveries, with planning and review scaled to the risk of the change.

## Get started

1. Clone the repository and pick a skill from the [catalog](docs/04_SKILLS_CATALOG.md).
2. Copy the whole skill folder to the directory your agent reads. For Antigravity, use the project's `.agents/skills/` directory. The [portable core guide](docs/PORTABLE_FOUNDRY.md) covers selective installation for Codex, Claude Code, and custom destinations.
3. Open a project session and mention the skill alongside your request. For example, “Use Método Fundido to add JSON output to my CLI. Keep the current output as the default and verify both formats.”

Skills use `SKILL.md` and may include references and scripts. Check the dependencies for each package. The [worker and reviewer profiles](docs/03_AGENT_MATRIX.md) describe roles that depend on the agent client's capabilities.

## What's included

- [Catalog of 43 skills](docs/04_SKILLS_CATALOG.md), including the core workflow and optional specialist packages.
- [Método Fundido](.agents/skills/metodo-fundido/SKILL.md) and [handoff and review](.agents/skills/handoff-review/SKILL.md).
- [Templates](templates/) for implementation plans, acceptance checks, architectural decision records, and delivery reports.
- [Tutorials](docs/08_STEP_BY_STEP_TUTORIALS.md), [adaptation guide](docs/06_ADAPTATION_AND_CUSTOMIZATION_GUIDE.md), and [project references](docs/00_FOUNDATIONAL_REFERENCES.md).

## Local secrets scanner

Run `bash install.sh` (Linux/macOS) or `.\install.ps1` (PowerShell) from the root of a Foundry clone with Git and Python 3.8+. The installer sets up a pre-commit hook for that clone and preserves custom hooks. To scan staged changes on demand, run `python3 .agents/scripts/pre_commit_secrets_shield.py`.

The [standalone session metrics collector](.agents/scripts/session_metrics_collector.py) reads local Antigravity logs.

[Foundry license (MIT)](LICENSE). The [OfficeCLI Morph examples](.agents/skills/morph-ppt/reference/styles/INDEX.md) keep their upstream Apache 2.0 license.
