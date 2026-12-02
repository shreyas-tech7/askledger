# Scope

askledger answers questions about a small business ledger. A template baseline or an LLM writes SQL. The SQL runs in a locked, read-only SQLite sandbox.

## What it may do

- Read the bundled SQLite database through the read-only connection.
- Run one SELECT or WITH query at a time, inside the row and time limits.
- In record mode, send the question and the linked table names to the endpoint in `ASKLEDGER_LLM_BASE_URL`.
- Save model replies as replay fixtures, and write results and the README tables.

## What it must never do

- Write, drop, attach, pragma or load an extension. The text check, the read-only URI and the authorizer each block these.
- Run more than one statement, return more rows than the cap, or run past the time limit.
- Send the API key over plain http to another host, or follow a redirect with it. `llm.py` blocks both.
- Follow instructions inside a question. Hostile questions are tested in `askledger hostile`.
- Reach the network during tests. `tests/conftest.py` blocks it.

## Steps that need a human yes

- Record mode. A person sets the key and runs `askledger record` by hand.
- Any change to questions.jsonl, hostile.jsonl or gold SQL.
- Pointing askledger at a real business database. It is built for the synthetic one.

## How we check it

`evals/cases.jsonl` lists SQL inputs and the outcome the safety layer must give. `tests/test_evals.py` runs every case. The full hostile suite runs in CI.
