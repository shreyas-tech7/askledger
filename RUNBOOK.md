# Runbook

askledger is a command line tool. It has no server.

## Start

1. Run `./init.sh`. It makes `.venv`, installs, lints and runs every test offline.
2. Run `.venv/bin/askledger ask "What were total sales last month?"`.
3. Run `.venv/bin/askledger demo` for the short demo.

## Stop

Nothing keeps running. Each command exits when it is done.

## Deploy

There is no deploy. `docs/index.html` is a static results page that opens from disk. A release is a git tag made by the owner.

## Roll back

1. Open a pull request that reverts the bad merge commit on `main`.
2. Wait for CI to pass, then merge.

## Check health

- `./init.sh` ends with `init.sh: all checks passed`.
- `askledger hostile` says every hostile query stopped with the expected outcome.
- `askledger readme --check` says the generated files are up to date.

## Rotate a key (owner does this)

Only record mode uses a key: `ASKLEDGER_LLM_API_KEY`, `GROQ_API_KEY` or `OPENROUTER_API_KEY`.

1. Make a new key on the provider's site.
2. Delete the old key there.
3. Set the new value in your shell. Keys never go in the repo or in a fixture.

## Common errors

- `Blocked`: the safety layer refused the query. The reason code says which layer.
- `SQLError`: the query was allowed but SQLite failed, for example on a bad column name. The pipeline tries a repair.
- Record mode says to set an https URL: the base URL is plain http to another host.
- `readme --check` fails: results changed. Run `askledger readme` and commit the output.
