# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

- Read PROJECT_CONTEXT.md next, then PROGRESS.md and DECISIONS.md.
- Run `./init.sh` before and after any change. It installs, lints, checks links and runs every test offline.
- Never type numbers into the README. Run `askledger readme`.
- Never edit questions.jsonl, hostile.jsonl or gold SQL to make a score go up.
- The safety layer is code. The read-only URI and the authorizer are always both on.
- Templates are built from dev questions only. Do not look at held-out questions when tuning.

### Commands

- Install, lint and test: `./init.sh`
- Test only: `.venv/bin/python -m pytest`
- Lint: `.venv/bin/ruff check src tests scripts` and `.venv/bin/ruff format --check src tests scripts`
- Generated files: `.venv/bin/askledger readme --check`
- Hostile suite: `.venv/bin/askledger hostile`
- Run: `.venv/bin/askledger ask "question"` and `.venv/bin/askledger demo`
- Build: `pip install -e .` (hatchling). No other build step.

### Folder map

- `src/askledger/`: safety layer, schema linking, templates, LLM generator, pipeline, evaluation, report.
- `src/askledger/data/`: the seeded database, frozen questions and the hostile suite.
- `tests/`: offline tests. `conftest.py` blocks the network.
- `results/`: evaluation output. Never edit by hand.
- `scripts/`: question and hostile suite writers, link checker, social preview.
- `evals/cases.jsonl`: SQL inputs and the outcome the safety layer must give, checked by `tests/test_evals.py`.
