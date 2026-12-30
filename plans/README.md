# Active Plans

Durable execution plans produced by the `real-work` skill (`.agents/skills/real-work/SKILL.md`).

When all phases of a plan are `Complete` or `Abandoned` and `Final Recap` + `Deployment Plan` are filled, move the plan to [`archive/`](archive/README.md) (`plans/archive/<slug>.md`) and move its row from this table to [`plans/archive/README.md`](archive/README.md).

Update a plan's In-Flight row in the same PR whenever a phase merges, and move the row to [`archive/README.md`](archive/README.md) when all phases complete.

## In-Flight Plans

| Plan | Issue / PR | Branch | Purpose |
|---|---|---|---|
| [validate-courses.md](validate-courses.md) | [#22](https://github.com/GCherry/teach/issues/22) | `feature/validate-courses` | Automated Course HTML link/anchor, quiz-parity, `<select>` default, and `plans/` archival hygiene validator + CI gate. |

## Completed & Archived Plans

See [`plans/archive/README.md`](archive/README.md).
