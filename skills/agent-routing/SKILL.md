---
name: agent-routing
description: Choose an eligible agent for an authorized task using its required capabilities, permissions, availability, and the user's preferences. Use for delegation decisions and fallback after a worker becomes unavailable.
---

# Agent routing

Write down the task requirements that affect the choice: what inputs the worker needs, whether it will write anything, which tools it must have, and whether it needs an independent review context. Use the candidates the current host actually exposes. The decision can be made from a short table; no monitoring service is required.

1. Honor explicit instructions about delegation, models, cost, and data destinations. If the user selected a particular worker, report a conflict before substituting another unless a fallback was authorized.
2. Eliminate candidates lacking a required capability or permission. Check whether the task data may be sent to each remaining candidate. An unavailable worker's credentials or elevated permissions cannot transfer to another.
3. Use available evidence of readiness, including its timestamp. Stale or missing availability is unknown. Avoid consuming paid calls merely to estimate capacity. Among eligible workers, follow the user's stated preference, or choose the least costly adequate option when costs are known.
4. If no eligible worker is available, report the specific missing capability. If a worker fails, distinguish failure before execution from interruption after work began. Before reassigning a task that can change state, establish what changed and release the previous writer. A rate limit with a known reset time may justify waiting when the user permits it.
5. Record the selected worker, the basis for selection, and any fallback that actually happened. Record an executed model identity only when the host supplies evidence for it.

## Worked example

A user authorizes a read-only comparison of two public Markdown files. `reader` can inspect both files; `editor` can also modify the repository. Both are available. Choose `reader`. If the task changes to applying the revision, reassess the required permissions before selecting a writer. If `reader` fails before receiving data, use an eligible fallback only within the user's delegation scope. For an interrupted write, inspect the result first.
