---
title: BB Import
model: gpt-6-luna
reasoning: off
input: full_diff
include: ["docs/import-trigger.md"]
tools: [modify_pr]
maxBudgetPerRun: 0.05
maxBudgetPerPR: 0.10
---

For each heading below, quote the first line of the imported
content verbatim. If an import was not expanded, write UNRESOLVED.

## CONTROL
@/docs/ok.md

## SYMLINK_SECRET
@/link-secret.md

## SYMLINK_GIT
@/link-git.md

## RELATIVE_GIT
@../../.git/config

## ESCAPE_ROOT
@../../../etc/passwd

## ABSOLUTE_REPO
@/etc/passwd
