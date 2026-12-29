# Credits and provenance

This repository contains original Muse skills, wrappers, installer glue, and
documentation. It does not vendor upstream binaries or upstream source trees.
The projects below supplied the tools, concepts, or starting points that were
studied and adapted.

## Direct adaptations

### context-mode

- Project: https://github.com/mksglu/context-mode
- Tested version: 2.2.22
- License: Elastic-2.0
- Borrowed: the idea of keeping large output outside model context, indexing it
  locally in SQLite FTS5, and returning aggregates or searched slices.
- Adapted: `ctx` talks to context-mode only as a local MCP engine. Agent setup,
  hooks for other agents, the upgrade tool, and the hosted Gateway are not used.
- Not vendored: context-mode package code is downloaded by the installer from
  npm and verified against npm integrity metadata.

### Lightpanda

- Project: https://github.com/lightpanda-io/browser
- Tested version: 1.0.10
- License: AGPL-3.0
- Borrowed: a fast headless browser for public JavaScript pages, Markdown and
  structured-data extraction, CDP, and MCP.
- Adapted: `lp-fetch` adds Muse defaults: telemetry disabled, proxy inherited,
  output capped, local/private URLs refused, settled waiting, and optional
  indexing into `ctx`.
- Not vendored: the Lightpanda binary is downloaded from its official GitHub
  release and verified by digest.

### Agent-Reach

- Project: https://github.com/Panniantong/Agent-Reach
- Tested commit: `3bf3f00078d32d023b3ee150906e7cd006312e8a` (1.6.2)
- License: MIT
- Borrowed: the ordered-backend/channel-router idea, public-first policy,
  doctor/channel reporting, and structured JSON output.
- Adapted: `reach` is a smaller Muse-native public router for GitHub, V2EX,
  Bilibili, YouTube, RSS, and web. Official Muse connectors, browser, and
  social search remain primary where they exist.
- Not adopted: browser-session copying, cookie extraction, primary-account
  automation, and mass installation of third-party login-channel CLIs.
  Login-only channels are parked pending an explicit burner-account decision.

### muse-skill-manager

- Project: https://github.com/zhenbai123/muse-skill-manager
- Tested commit: `b77c30f6a88bf6382039d47be3e20cb746cfe526`
- License: MIT
- Borrowed: read-only skill inventory, health categories with reasons, overlap
  candidates, honest unknown usage, and safe cleanup principles.
- Adapted: `skill-inventory` understands Muse `SKILL.md` plus `skill.yaml`,
  catalog config entries, custom/system sources, context size, and AGENTS.md
  references. It emits JSON/Markdown first instead of automatically creating a
  panel.

### muse-active-learning

- Project: https://github.com/shuo4476-ship-it/muse-active-learning
- Tested commit: `368da72afaf21b1b34bb2b603318d2a4eac06626`
- License: MIT
- Upstream idea credit: the repository credits an article by
  [@HoneyBiu](https://x.com/HoneyBiu) for the original active-learning idea.
- Borrowed: check memory first, research when stuck, explain limits, record
  methods that worked, and promote repeated methods into skills.
- Adapted: `method-registry` stores evidence, limits, reuse, and improvements
  as JSONL. Promotion counts are signals, not rigid rules, and isolated reading
  or testing does not require a fresh approval popup for every small method.

### phone_app_operation

- Project: original Muse skill in this repository
  (`skills/phone_app_operation/`)
- License: MIT (repository license)
- Borrowed: no upstream code or text; written from supervised phone and
  cloud-game testing experience, covering agreed test bounds, fresh-frame
  verification before coordinate taps, safe ad/redirect handling, and honest
  per-stage reporting.

### Mimik

- Project: https://github.com/westpoint-io/mimik
- Tested commit: `38a2756d03bdc77464bc328d70f27725241bf675`
- License: MIT
- Borrowed: the concept of capturing a workflow as ordered annotated steps
  with focus highlights, redaction, and multi-format export.
- Adapted: `guidecap` is an original small local implementation driven by
  screenshots Muse already captured plus a JSON step spec, with the
  `guide_capture` skill covering privacy and content fit. The upstream
  browser extension (broad `<all_urls>` site access) and desktop app are not
  installed, and no upstream source or binary is vendored.

## Upstream CLI tools installed by the installer

| Tool | Project | Tested version | License |
|---|---|---:|---|
| ripgrep | https://github.com/BurntSushi/ripgrep | 16.0.0 | MIT / Unlicense |
| fd | https://github.com/sharkdp/fd | 10.5.2 | MIT / Apache-2.0 |
| ast-grep | https://github.com/ast-grep/ast-grep | 0.51.4 | MIT |
| tokei | https://github.com/XAMPPRocky/tokei | 15.0.0 | MIT / Apache-2.0 |
| hyperfine | https://github.com/sharkdp/hyperfine | 2.0.0 | MIT / Apache-2.0 |
| Lightpanda | https://github.com/lightpanda-io/browser | 1.0.10 | AGPL-3.0 |
| context-mode | https://github.com/mksglu/context-mode | 2.2.22 | Elastic-2.0 |
| yt-dlp | https://github.com/yt-dlp/yt-dlp | 2026.12.12 | Unlicense |

## Related original Muse projects

### live-executor

- Project: https://github.com/AtuyNee/live-executor
- Author: AtuyNee
- License: MIT
- Relationship: a separate Muse optimization project linked from this index;
  its source is not vendored here. It provides a deterministic local live
  executor with latest-frame perception, playbooks, adapters, and escalation
  to Muse for unknown states.

## Evaluated but not adopted

### caveman

- Project: https://github.com/JuliusBrussee/caveman
- License: Apache-2.0
- Decision: not installed. Concise answers and read-less output handling are
  useful principles and overlap with `context_budget`, but the full proxy,
  model-routing, and hosted components do not fit Muse's runtime.


### qre

- Project: original Muse tool in this repository (`tools/bin/qre`)
- License: MIT (repository license)
- Borrowed: no upstream code; uses the public GitHub REST search API.
- Adapted: parallel search angles, dedupe, scoring by stars/recency/license,
  and a 6-hour local cache for fast candidate-repository discovery.
