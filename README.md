# TEN-Day5-Git-Branching-Workflows ? Git Branching Workflows

## Title
Git branching, conflict resolution, and pull-request workflow.

## Internship Assignment/Day
TEN Software Engineering Internship ? Day 5: Git branching and collaboration.

## Problem Statement
Parallel changes need an isolated, reviewable workflow with predictable conflict resolution and releases.

## Objectives
Use actual feature branches; reproduce and resolve a merge conflict; document a PR/review process; maintain a semantic release tag.

## Technologies
Python 3 standard library, Git, GitHub CLI.

## Tools Required
Python 3.9+, Git, authenticated `gh` CLI for remote steps; no packages.

## Architecture
A small task-priority utility and tests are the code under change; Git history and `docs/` show the collaboration workflow.

## Folder Structure
`src/` utility; `tests/`; `docs/` workflow, release notes, and review checklist.

## Installation
Clone repository; Python 3.9+ and Git required. No package installation.

## Execution
Run `python src/task_priority.py`; follow `docs/branching-workflow.md` for branch and PR steps.

## Testing
Run `python -m unittest discover -s tests -v`.

## Screenshots/Diagrams (if applicable)
No GUI screenshot is needed. The merge resolution and review scope are recorded in `docs/` and Git history.

## Key Concepts
Branches, commits, merge conflicts, pull requests, code review, semantic versioning, release tags.

## Learning Outcomes
Practice isolated changes, conflict resolution, review discipline, and traceable releases.
