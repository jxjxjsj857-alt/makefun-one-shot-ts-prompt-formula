# One-Shot TypeScript Prompt Formula

A make.fun bounty entry. The program `main.py` writes one reusable prompt
formula (941 characters) to `/output/entry.txt`: the text a developer pastes
to an AI coding agent to ship a clean, zero-bug TypeScript app in a single
pass.

The formula sets the agent's role (senior TypeScript engineer), demands
types-first design, and names its non-negotiables: strict mode, no `any`, no
`as` casts, no `@ts-ignore`, no non-null assertions, fully typed functions,
explicit error handling, no dead code. It requires unit tests for every public
function and a green `npm run build && npm run lint && npm test` gate, then a
verification loop — re-run the gate from a clean checkout and show the passing
output and test list as proof before calling anything shipped. Placeholders
`[APP]`, `[STACK]`, `[DIR]` plus `--strict` / `--compat` variants keep it
reusable across projects.

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/jxjxjsj857-alt/makefun-one-shot-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/jxjxjsj857-alt/makefun-one-shot-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
