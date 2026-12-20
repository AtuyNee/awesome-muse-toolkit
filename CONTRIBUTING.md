# Contributing

Contributions should keep the toolkit lighter, not heavier.

Managed Muse skill/tool changes are queued during the day and synchronized
once with the daily Log resource Muse batch. That batch updates
`toolkit.json`, `README.md`, and `CREDITS.md`, runs the maintainer-only
`scripts/maintainer/sync-from-muse.py`, runs the tests, makes one push, and
verifies CI. Visitors do not need the maintainer sync script.

- Credit the original project for every adapted idea or tool.
- State what was borrowed, what changed, and what was deliberately not adopted.
- Do not vendor upstream binaries or source trees without a license review.
- Do not add cookies, sessions, tokens, API keys, browser profiles, account
  data, or private identifiers.
- Prefer public/official routes and capped structured output.
- Add local evidence for performance claims: date, sample, command shape, and
  limits. Do not present upstream benchmark claims as local results.
- Keep skills small enough to load without burdening context.
