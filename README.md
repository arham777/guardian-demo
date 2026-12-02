# Ledger

A tiny bookkeeping service used to demonstrate Guardian.

## Contributing rules

- Database queries must use bound parameters. Never build SQL with f-strings or string concatenation.
- Never call a shell: subprocess calls take an argument list and never use `shell=True`.
- Secrets such as database passwords come from environment variables, never from source code.
- Every module has tests under `tests/`.
