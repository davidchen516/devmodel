# devmodel

A tiny Python statistics library, maintained as a **dsh-superagent** testbed:
a Qwen4Max development agent works each Issue in its own session, and a Codex
agent independently reviews every change before it is merged and the Issue is
closed.

## Library

```python
from devmodel import stats

stats.mean([1, 2, 3])      # 2.0
stats.median([3, 1, 2])    # 2
```

## CLI

```sh
python3 -m devmodel --stat mean 1 2 3
python3 -m devmodel --stat median 3 1 2
```

## Tests

```sh
python3 -m pytest
```

## Working with the agent

- Open an Issue (or comment on one) containing `@davidchen516 <request>`.
- Only allow-listed GitHub accounts can assign work to the agent.
- The agent acknowledges, develops in its own worktree, requests an independent
  Codex review of the latest commit, and — once Codex approves and all
  acceptance checks pass — merges the PR and closes the Issue.
