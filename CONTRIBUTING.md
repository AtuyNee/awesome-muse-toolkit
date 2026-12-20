# Contributing

Contributions should keep the toolkit lighter, not heavier.

When adding, changing, or removing a managed skill/tool, update
`toolkit.json`, `README.md`, and `CREDITS.md` in the same change, run
`tools/sync-from-muse.py`, run the tests, and verify CI after pushing.

- Credit the original project for every adapted idea or tool.
- State what was borrowed, what changed, and what was deliberately not adopted.
- Do not vendor upstream binaries or source trees without a license review.
- Do not add cookies, sessions, tokens, API keys, browser profiles, account
  data, or private identifiers.
- Prefer public/official routes and capped structured output.
- Add local evidence for performance claims: date, sample, command shape, and
  limits. Do not present upstream benchmark claims as local results.
- Keep skills small enough to load without burdening context.
