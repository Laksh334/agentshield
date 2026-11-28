# CLAUDE.md

## Project goal

AgentShield is a security scanner for AI agents and MCP (Model Context Protocol) servers.
It inspects an MCP server's tools for hidden prompt-injection instructions, flags risky
permission combinations, runs simulated injection attacks against local test agents, and
produces a security report. This is a portfolio project: code should be clear enough that
the author can explain every part.

## Planned architecture

All logic lives in the scanner core; every other component is a thin layer on top of it.

1. **Scanner core** (`src/agentshield/`): loads MCP tool definitions, runs checks
   (injection detection, permission analysis, attack simulation), returns structured findings.
2. **CLI** (`src/agentshield/cli.py`, Typer): `agentshield ...` commands that call the core
   and print or save reports.
3. **API** (FastAPI, planned): HTTP endpoints that call the core and return JSON reports.
4. **Dashboard** (React, planned): web UI that talks to the API to show scan results.
5. **GitHub Action** (planned): runs the CLI in CI and fails the build on serious findings.

## Coding conventions

- Python 3.11+, src layout, type hints on every function signature.
- Small, single-purpose functions; prefer plain data (dataclasses / Pydantic models) for findings.
- Every check has tests: at least one input that should be flagged and one that should not.
- Lint and format with ruff before committing: `ruff check .` and `ruff format .`.
- Never commit secrets; configuration goes in `.env` (template: `.env.example`).

## Commands (PowerShell, venv activated)

```powershell
pip install -e ".[dev]"   # install with dev tools
pytest                    # run tests
ruff check .              # lint
ruff format .             # format
agentshield --version     # run the CLI
```

## Safety rule: attack tests are local only

Simulated injection attacks may ONLY run against local test servers and agents that this
project starts itself (localhost / 127.0.0.1 / ::1). Never point attack code at third-party,
remote or production servers, and never add an option that makes that easy by default.
