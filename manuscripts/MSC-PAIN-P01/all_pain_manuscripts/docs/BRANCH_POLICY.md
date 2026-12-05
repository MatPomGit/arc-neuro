# Branch policy and cleanup record

The repository's canonical branch is `main`. New manuscripts or major research changes should be developed on topic-specific branches, reviewed as PRs, and merged only after technical checks and a documented scientific readiness decision. **Merging a research draft is not journal submission or evidence of hypothesis validation.**

## Completed cleanup, 2026-10-09

- PR #1, #2 and #3: previously merged into `main`.
- PR #4: merged into `main` as commit `d2b693041f6c993988e608e452744aeb1ffcb0b0`.
- `feat/arc-pain-research-quality-2026-10-08`: deleted after checking zero unmerged commits.
- `review/peer-review-readiness-2026-10-08`: deleted after checking zero unmerged commits.
- `feat/m01-full-theory-scispace-2026-10-08`: deleted after PR #4 merged and zero unmerged commits.
- Verification: [GitHub branch-cleanup run 37866066298](https://github.com/MatPomGit/arc-pain/actions/runs/37866066298) passed; the post-cleanup branch listing contained only `main`.

The one-time write-permission cleanup workflow was removed after it completed to minimize long-term CI privileges and maintenance overhead.

## Future branch handling

Before deleting any branch, verify its PR state, compare it to the protected/canonical branch and check that `ahead_by=0` or explicitly archive unique changes. Never force-delete a branch with unsaved research results. Avoid redundant long-lived release or review branches; release commits and annotated tags retain provenance after branch deletion.

`PROJECT_STATE.yaml`, M01 `READINESS.md`, and `REVIEW_RESPONSE_R1_R7.md` remain authoritative on scientific readiness and outstanding peer-review gates.

## Documentation consolidation, 2026-10-09

The `publication-review-2026-10-09` branch was found one commit ahead of `main`, with seven documentation files and no open PR. Its six TODO lists are retained and linked from the manuscript index and project state. The label “Done” in open tasks is replaced by “Acceptance criterion” to avoid implying completed scientific work. This branch is used for the consolidation PR rather than creating overlapping work. Merge and branch deletion must be verified separately; this record does not assert either operation has occurred.

Current navigation: root README -> manuscript/documentation indexes -> source records. Keep dated scientific audits at their existing paths to preserve provenance and links. Run `make check` before merging; this validates software and repository structure, not scientific readiness.
