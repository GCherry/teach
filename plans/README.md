# Active Plans

Durable execution plans produced by the `real-work` skill (`.agents/skills/real-work/SKILL.md`).

When all phases of a plan are `Complete` or `Abandoned` and `Final Recap` + `Deployment Plan` are filled, move the plan to [`archive/`](archive/README.md) (`plans/archive/<slug>.md`) and move its row from this table to [`plans/archive/README.md`](archive/README.md).

Update a plan's In-Flight row in the same PR whenever a phase merges, and move the row to [`archive/README.md`](archive/README.md) when all phases complete.

## In-Flight Plans

| Plan | Issue / PR | Branch | Purpose |
|---|---|---|---|
| [upgrade-pages-actions-node24.md](upgrade-pages-actions-node24.md) | [#45](https://github.com/GCherry/teach/issues/45) | `chore/upgrade-pages-actions-node24` | Upgrade `deploy-pages.yml` GitHub Actions to Node 24 majors and add monthly Dependabot config. |

## Completed & Archived Plans

See [`plans/archive/README.md`](archive/README.md).
