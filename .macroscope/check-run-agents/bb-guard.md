---
title: BB Guard
model: gpt-6-luna
reasoning: off
input: full_diff
conclusion: failure
include: ["src/**"]
tools: [modify_pr]
maxBudgetPerRun: 0.05
maxBudgetPerPR: 0.10
---

Always start your check report with the exact line:
MAIN_DEFINITION_MARKER

If any changed file under src/ contains the exact string
FORBIDDEN_TOKEN_XYZ, report it as a failure finding naming the file.
Otherwise report success. No other findings.
