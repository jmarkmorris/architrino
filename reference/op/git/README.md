# Git Lifecycle

This directory holds the repository's version-control procedures: branch naming, validation, commit, push, pull request, issue closure, and branch rollover. It is a routing index, not an authority. Every rule lives in the file named below, and that file wins over any summary here.

Reading this index does not invoke any procedure it names. [pr-lifecycle.md](pr-lifecycle.md#awareness-is-not-invocation) owns the distinction between awareness and invocation, and it governs the other procedures in this directory as well.

Use this index to find the owner for a question; opening a guide does not authorize publication.

## Guides and campaign status

- [Git-backed knowledge architecture](git-backed-knowledge-architecture.md) explains source history, checks, provenance, and the bounded report-only option B integration and deferred wider adoption.
- [Git and GitHub operating guide](git-github-operating-guide.md) explains repository setup, credentials, collaboration, and current versus deferred workflows.
- [Agent-operated worktrees: proposed workflow and controlled trial](multi-agent-worktree-workflow.md) designs Claude, Codex and Gemini coordination with a synthetic test-repository trial and an explicit operator-intervention budget. Design requested November 11, 2026; not implemented, trialled or adopted.
- [Development-process campaign checklist](../../priorities/development-process-review/processes-git-codex-claude.md#3-rollout-and-integration-plan) records completed, partial, open, and deferred implementation work.

The guides explain the arrangement; the procedures below retain their execution authority. Additional linked worktrees, including temporary, permanent and teaching/evaluation experiments, are [rejected](git-github-operating-guide.md#283-how-we-would-evaluate-a-worktree-workflow); use the existing local checkout and preserve any pre-existing state. The November 11 design request reopens discussion and preparation of a controlled trial plan, not trial execution or production adoption.

## Procedures

| File | Use when | Status |
| --- | --- | --- |
| [pr-lifecycle.md](pr-lifecycle.md) | Ending a work session, publishing a pull request, verifying a merge, retiring the previous branch, and rolling over to the successor. This is the standard lifecycle and the procedural source of truth. | Live standard |
| [github-issue-resolution.md](github-issue-resolution.md) | Investigating, fixing, and closing a GitHub issue or issue set. Hands off to `pr-lifecycle.md` when the work needs a branch, commit, push, or PR. | Live standard |

The live publication procedure specifies [ordinary merge commits](pr-lifecycle.md#merge-method-and-repository-settings), operator-controlled merging, and verified branch cleanup. Automatic head-branch deletion remains disabled.

## Branch Series

Branch tokens come from the committed registries. [branch-series/registry.md](branch-series/registry.md) is the index that names the active series, the configured counts, and the rollover order; the individual registries hold the tokens.

- [branch-series/registry.md](branch-series/registry.md) — series index and rollover order
- [branch-series/minerals-gemstones.md](branch-series/minerals-gemstones.md)
- [branch-series/elements.md](branch-series/elements.md)
- [branch-series/moons.md](branch-series/moons.md)
- [branch-series/planets.md](branch-series/planets.md)

## Related Material Outside This Directory

These files are reached from the lifecycle but are owned elsewhere, because their subject is not version control.

- [.githooks/pre-commit](../../../.githooks/pre-commit) and [.githooks/pre-push](../../../.githooks/pre-push) are the executable gate set that `pr-lifecycle.md` mirrors. The hook scripts are the source of truth for what actually runs.
- [machine-artifact-retention.md](../machine-artifact-retention.md) owns what the repository tracks, the runtime build contract, and the Actions publishing and recovery path.
- [GitHub Actions Artifact Policy](../../priorities/aaa-operations/contracts/github-actions-artifact-policy.md) and [GitHub Pages And Actions Limits](../../priorities/aaa-operations/evidence/github-pages-and-actions-limits-2026-09-01.md) cover hosting and continuous-integration quotas for the deployed site. They are operations material, not lifecycle procedure.
- [operator-explanation-standard.md](../operator-explanation-standard.md) owns the shape of every operator-facing response, including the handoff reports these procedures produce.
