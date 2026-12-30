# Git & GitHub Workflow Guide

A concise, practical reference covering daily branching, pull requests, and merge conflict resolution.

## Branch & Merge Flow

```mermaid
flowchart LR
    M1["main (stable)"] --> B["git checkout -b feat/my-change"]
    B --> C["Edit + Commit"]
    C --> P["git push -u origin feat/my-change"]
    P --> PR["Open Pull Request"]
    PR --> R["Review & Checks"]
    R --> M2["Merge into main + Delete Branch"]
```

## Core Command Reference

| Goal | Command |
| :--- | :--- |
| Check current changes | `git status` / `git diff` |
| Start a new feature branch | `git checkout -b feat/short-name` |
| Stage & commit | `git add file.py && git commit -m "Explain change"` |
| Sync latest `main` | `git checkout main && git pull origin main` |
| Push branch & track | `git push -u origin feat/short-name` |
| Open a PR (`gh` CLI) | `gh pr create --base main --fill` |
| Undo unstaged edits | `git restore file.py` |
| View short history graph | `git log --oneline --graph --decorate -n 10` |

## Resolving a Merge Conflict (Step by Step)
When two branches edit the same lines, Git inserts conflict markers:

```text
<<<<<<< HEAD
learning_rate = 0.01
=======
learning_rate = 0.005
>>>>>>> feat/tune-lr
```

1. Decide which line(s) to keep (or combine them).
2. **Delete all three markers** (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Test your code, then finish the merge:
   ```bash
   git add path/to/file.py
   git commit -m "Resolve learning_rate conflict"
   ```

## Practice Exercises
1. Create a branch `docs/add-note`, add one line to a local scratch file, commit, push, and open a PR.
2. Intentionally edit the same line on `main` and a feature branch, merge, and resolve the conflict cleanly.
3. Run `git log --oneline --graph -n 10` to verify your clean history.
