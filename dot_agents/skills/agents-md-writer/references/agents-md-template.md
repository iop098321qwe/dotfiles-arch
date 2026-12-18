# AGENTS.md

## Purpose

State the document purpose and audience. Include an explicit sentence
that all work must follow best practices and industry standards where
applicable.

## Scope

Define what this AGENTS.md covers and what it does not cover.

## Formatting Rules

- Limit lines to 80 characters.
- Allow exceptions only for URLs, code blocks, tables, hashes, or
  unbreakable commands. Call out exceptions inline.

## Quick Start

Provide the shortest path to set up and run the project.

## Environment

List required versions, OS constraints, and environment variables.

## Repository Overview

Summarize top-level directories and their roles.

## Tracked Files Overview

List tracked source and config files in directory order with a
one-line purpose. Summarize tracked generated-output directories once
instead of enumerating every generated file.

## Architecture

Describe key components and data flow at a high level.

## Commands

List authoritative commands for build, run, and common tasks.

## Testing

Document test commands, coverage requirements, and test structure.

## Linting and Formatting

Document lint/format commands and config locations.

## CI and Release

Summarize CI checks, release steps, and deployment flow.
Require standalone, changelog-ready Conventional Commit headers; keep
commit bodies and PR descriptions supplemental. Document only verified
release filters and section mappings.

## Conventions

Define coding standards, naming, logging, and error handling rules.
Include an explicit rule that agents must never read, create, edit,
delete, move, stage, commit, or otherwise touch `todo.txt`; only the
user may modify it manually.

## Security and Compliance

Document security practices, secret handling, and compliance needs.

## Dependencies and Services

List key external services, databases, queues, and storage.

## Troubleshooting

Provide common failure modes and fixes.

## Refining Existing AGENTS.md

Include steps to improve clarity, remove stale guidance, and optimize
for AI consumption. Keep this section maintained.

## Maintenance

Explain the self-audit loop: after any code change, re-check this file
against the repo and update it. Do not record update notes or logs.

- Always commit `AGENTS.md` changes in a separate `chore` Conventional
  Commit containing only `AGENTS.md` changes. Never use `docs` for them.
