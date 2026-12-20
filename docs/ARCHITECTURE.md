# Architecture

## Layers

1. **Muse primary routes** — browser search/open, social search, official
   connectors, memory, goals, and Secure Vault login flows.
2. **Skills** — small playbooks that tell Muse when to use each route and where
   the safety boundary is.
3. **Wrappers** — deterministic CLI glue with capped output and explicit
   failure states.
4. **Upstream tools** — downloaded from official sources by the installer and
   verified by digest/integrity where available.
5. **Local state** — context-mode index data and the method registry live under
   `~/workspace`, outside this repository.

## Routing rules

- Known small slice: read/search it directly.
- Large or noisy output: aggregate with a script or index it with `ctx`.
- Public JavaScript page: try `lp-fetch` when Markdown/structured data is
  enough.
- Structured public platform data: try `reach`.
- Login, purchase, takeover, visual QA, bot challenge: use Muse's cloud
  browser route.
- Sensitive signup: use the separately approved local Chromium + verified
  proxy route, not Lightpanda and not cookie copying.
- Stuck or result mismatch: use `active_learning`, record only verified
  methods, and promote stable reusable workflows to skills.

## What is intentionally absent

- Upstream binaries and source trees.
- Browser profiles, cookies, sessions, tokens, API keys, or account data.
- A hosted gateway or model-routing proxy.
- Automatic skill deletion or cleanup.
- Automatic visual panel generation.
