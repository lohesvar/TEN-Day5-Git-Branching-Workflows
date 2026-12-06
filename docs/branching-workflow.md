# Branching and pull-request workflow

1. Start clean: `git switch main`, `git pull --ff-only`.
2. Create a focused branch: `git switch -c feature/priority-label`.
3. Make one coherent change and run `python -m unittest discover -s tests -v`.
4. Commit with an imperative message (`feat:`, `fix:`, `test:`); push the branch.
5. Open a PR using `gh pr create --base main --fill`; explain scope and tests.
6. Review diff, tests, and acceptance criteria; address feedback in follow-up commits. Merge only after required checks and approval.
7. Release with annotated semantic tag: `git tag -a v1.0.0 -m "Release v1.0.0"`; push the tag.

## Demonstrated history
The repository includes two real local feature branches editing the same release-status line. Their merge conflict was resolved on the integration branch, committed, and retained in Git history. `docs/release-notes.md` records the resulting content. `docs/code-review.md` is a local review checklist, not a claim of independent GitHub review.
