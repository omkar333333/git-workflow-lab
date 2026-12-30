# git-workflow-lab

Hands-on sandbox for practicing clean Git and GitHub engineering workflows.

## Workflows Practiced
- **Issue tracking:** Opening, scoping, commenting, and closing issues with clear resolution reasons.
- **Feature branching:** Creating short-lived branches off `main` and deleting branches after merge.
- **Pull requests:** Opening descriptive PRs, reviewing diffs, merging cleanly, and keeping history tidy.
- **Commit hygiene:** Writing concise, meaningful commit messages using a verified GitHub noreply email.

## Quick Reference
```bash
git checkout -b feat/short-description
git add .
git commit -m "Describe the change clearly"
git push -u origin feat/short-description
gh pr create --base main --fill
```

## Notes
- Used purely for experimenting with Git/GitHub workflows so production and learning repos (like [`genai-2027`](https://github.com/omkar333333/genai-2027)) stay clean.
