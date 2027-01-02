**English** | [Bahasa Indonesia](README.id.md)

# Awesome Muse Toolkit

[![CI](https://github.com/AtuyNee/awesome-muse-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/AtuyNee/awesome-muse-toolkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A curated index of skills, wrappers, and optimization tools adapted for a
[Muse](https://muse.ai) personal agent environment.

This is not a dump of upstream projects. Each item was studied, tested in
isolation where practical, and then adapted to Muse's filesystem, browser,
connectors, memory, and safety boundaries. Original projects are credited in
the tables below and in [CREDITS.md](CREDITS.md). Upstream binaries and source
packages are **not** vendored here.

## Contents

- [Skills](#skills)
- [Muse wrappers](#muse-wrappers)
- [Upstream CLI tools](#upstream-cli-tools)
- [Related Muse projects](#related-muse-projects)
- [Evaluated but not adopted as-is](#evaluated-but-not-adopted-as-is)
- [Install](#install)
  - [Start here: minimal token-saving package](#start-here-minimal-token-saving-package)
  - [Full install](#full-install)
- [Design principles](#design-principles)
- [Benchmarks and evidence](#benchmarks-and-evidence)
- [Credits and licenses](#credits-and-licenses)

## Skills

| Skill | What it does | Adapted from / inspired by |
|---|---|---|
| [`context_budget`](skills/context_budget/) | Keeps large tool/page output out of context with aggregation, local FTS5 indexing, capped slices, and a complementary public-page browser route. | [context-mode](https://github.com/mksglu/context-mode), [Lightpanda](https://github.com/lightpanda-io/browser) |
| [`internet_reach`](skills/internet_reach/) | Routes public GitHub, V2EX, Bilibili, YouTube, RSS, and web reading through deterministic tools while keeping official connectors/browser/social search primary and login channels parked. | [Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| [`skill_inventory`](skills/skill_inventory/) | Read-only inventory and health audit for Muse system/custom skills, overlap candidates, context size, and honest unknown usage. | [muse-skill-manager](https://github.com/zhenbai123/muse-skill-manager) |
| [`retro_web1_anime_ux`](skills/retro_web1_anime_ux/) | Designs Web 1.0 anime community interfaces (VNDB, nyaa, 4chan, Discuz forums, moe-desktop): flat border play, page margins, no emboss, stable colors, moe essence, high-value UX. | Original, written for the maintainer's catch-all inbox redesign |
| [`active_learning`](skills/active_learning/) | Inventories the user's existing resources and access constraints before proposing where something runs or deploying through a restricted route, checks memory/methods/skills/connectors first, researches reliable sources, tests in isolation, carries agreed execution through, trusts steps the user already tried and switches route when a flow breaks, verifies the exact user path against existing data and public templates from a new deployer's seat, records verified methods, promotes stable workflows to skills, matches effort to small interface fixes, keeps joint work with another agent actually synced before the next test round, makes motion and tap feedback actually perceptible on the phone, contains mobile overlays with the back control always reachable, presents the user's own artwork clean without added borders or backgrounds, ships sample content safe by default so invented facts never publish, does its own share of documentation and assessment first when the user is validating something themselves, and gives the smallest set of distinguishing categories with the user's own terms confirmed when they design their own format. | [muse-active-learning](https://github.com/shuo4476-ship-it/muse-active-learning) |
| [`guide_capture`](skills/guide_capture/) | Turns ordered workflow screenshots into annotated guides for tutorials, Facebook carousels, YouTube walkthroughs, onboarding, and documentation, with numbered focus boxes, blur redaction, and local Markdown/HTML/JSON plus optional MP4/GIF export. No account, upload, telemetry, or AI API. | [Mimik](https://github.com/westpoint-io/mimik) concept |
| [`phone_app_operation`](skills/phone_app_operation/) | Navigates and tests apps or cloud games on the user's phone through ADB or a stream: agreed test bounds, foreground-app and fresh-frame checks before coordinate taps, safe ad/redirect handling, time estimates that let the user leave during long tests and already price in reconnects, backoff waits, and repeated measurements, with a report at the upper bound, returning the phone to the user's app afterwards, re-verifying the focused field after the keyboard opens before typing anything sensitive, never guaranteeing speed before the end to end path is measured, and reporting only the stage actually reached. | Original, written from supervised phone and cloud-game testing |

## Muse wrappers

These wrappers are original glue code for Muse. They do not replace the
upstream projects credited beside them.

| Command | Purpose | Upstream / credit |
|---|---|---|
| [`ctx`](tools/bin/ctx) | Runs and indexes large output through a local context-mode MCP engine; returns aggregates or relevant slices with a stdout cap. | [context-mode](https://github.com/mksglu/context-mode) |
| [`lp-fetch`](tools/bin/lp-fetch) | Safe defaults for Lightpanda public-page fetching: telemetry off, proxy inherited, output capped, local/private URLs refused. | [Lightpanda](https://github.com/lightpanda-io/browser) |
| [`reach`](tools/bin/reach) | Public-first structured router for GitHub, V2EX, Bilibili, YouTube search/metadata/subtitles, RSS, and web. Login-only channels are explicitly parked. | [Agent-Reach](https://github.com/Panniantong/Agent-Reach), [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| [`skill-inventory`](tools/bin/skill-inventory) | Read-only Muse skill inventory with `SKILL.md` + `skill.yaml` awareness, health flags, and overlap candidates. | [muse-skill-manager](https://github.com/zhenbai123/muse-skill-manager) |
| [`method-registry`](tools/bin/method-registry) | JSONL registry for verified methods, evidence, limits, reuse, improvements, and skill-promotion candidates. | [muse-active-learning](https://github.com/shuo4476-ship-it/muse-active-learning) |
| [`guidecap`](tools/bin/guidecap) | Builds an annotated guide from step screenshots and a JSON spec: numbered focus boxes, blur redaction, PNG re-encode without source metadata, Markdown/HTML/JSON output, optional MP4/GIF (needs Pillow; ffmpeg for video/gif). Fully local. | [Mimik](https://github.com/westpoint-io/mimik) concept; original implementation |
| [`qre`](tools/bin/qre) | Quick reverse-engineer search: parallel GitHub API angles, dedupe, score by stars/recency/license, 6-hour cache; finds candidate repositories/maps fast without scraping. | Original Muse tool; GitHub REST API |
| [`install-cli-tools.py`](tools/install-cli-tools.py) | Installs/updates the upstream CLI tools below into `~/workspace/tools`, verifies published digests/integrity where available, and records provenance. | See upstream table |

## Upstream CLI tools

The installer downloads these from their official release/package sources. It
does not bundle their binaries in this repository.

| Tool | Tested version | Use in Muse | License |
|---|---:|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | 16.0.0 | Fast recursive text/code search | MIT / Unlicense |
| [fd](https://github.com/sharkdp/fd) | 10.5.2 | Fast file/directory discovery | MIT / Apache-2.0 |
| [ast-grep](https://github.com/ast-grep/ast-grep) | 0.51.4 | Structural code search and rewriting | MIT |
| [tokei](https://github.com/XAMPPRocky/tokei) | 15.0.0 | Code statistics by language | MIT / Apache-2.0 |
| [hyperfine](https://github.com/sharkdp/hyperfine) | 2.0.0 | Repeatable command benchmarking | MIT / Apache-2.0 |
| [Lightpanda](https://github.com/lightpanda-io/browser) | 1.0.10 | Complementary headless browser for public JS pages | AGPL-3.0 |
| [context-mode](https://github.com/mksglu/context-mode) | 2.2.22 | Local MCP engine for large-output indexing/search | Elastic-2.0 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | 2026.12.12 | Public video metadata, search, and subtitles | Unlicense |

## Related Muse projects

| Project | What it does | Credit / license |
|---|---|---|
| [live-executor](https://github.com/AtuyNee/live-executor) | Deterministic local live executor for Muse: latest-frame perception, validated playbooks, browser/Android/CLI adapters, reflex navigation, and escalation to Muse when a state is unknown. Kept as a separate repository; not vendored here. | AtuyNee, MIT |

## Evaluated but not adopted as-is

| Project | Decision |
|---|---|
| [caveman](https://github.com/JuliusBrussee/caveman) | Not installed. Its concise-output and read-less principles overlap with `context_budget`; the full proxy/model-routing system does not fit Muse's runtime. |
| Agent-Reach login channels | Parked. No browser-cookie copying, primary-account automation, or mass installation of third-party channel CLIs. A login channel needs a separate burner-account decision. |
| muse-skill-manager panel | Not generated automatically. `skill-inventory` emits JSON/Markdown first; a visual panel can be built on demand from that data. |
| muse-active-learning global snippet | Not copied verbatim. The method registry keeps the learning loop without forcing GitHub search or approval for every small method. |

## Install

Reading this repository does not install anything: every Muse has its own
workspace, so the skills, wrappers, and upstream tools below only exist on a
machine after they are copied and installed there. Most people should start
with the minimal package and add the rest only when a real task needs it.
Installing everything up front adds maintenance and context load without
saving tokens.

### Start here: minimal token-saving package

This is the generally useful core: search and aggregate before reading large
output, keep raw output in a local index, fetch public pages through a light
complementary browser, and record methods that actually worked.

- Skills: `context_budget`, `active_learning`
- Wrappers: `ctx`, `lp-fetch`, `method-registry`
- Upstream tools: `rg` (ripgrep), `fd`, `context-mode`, `lightpanda`

```bash
git clone https://github.com/AtuyNee/awesome-muse-toolkit.git
cd awesome-muse-toolkit

mkdir -p ~/workspace/custom-skills ~/workspace/tools/bin ~/workspace/methods
cp -R skills/context_budget skills/active_learning \
  ~/workspace/custom-skills/
cp tools/bin/ctx tools/bin/lp-fetch tools/bin/method-registry \
  ~/workspace/tools/bin/
cp tools/install-cli-tools.py ~/workspace/tools/
chmod +x ~/workspace/tools/bin/* ~/workspace/tools/install-cli-tools.py

# Selective install: only the upstream tools this package needs.
# The installer prints each tool's version as it verifies it.
~/workspace/tools/install-cli-tools.py rg fd context-mode lightpanda

export PATH="$HOME/workspace/tools/bin:$PATH"
rg --version
fd --version
ctx doctor
LIGHTPANDA_DISABLE_TELEMETRY=true lightpanda version
method-registry list
```

Installing the tools alone does not change behavior. Record the habit where
your Muse will keep it (for example in `AGENTS.md` or memory): search and
aggregate before reading large output, prefer official/public routes first,
use `ctx` for output that would flood the context, and record verified
methods with `method-registry`. Note that `~/workspace/tools/bin` is not on
the default `PATH`; either export it in each shell that needs it or record
that prefix in the same place.

Add the rest later, only when needed:

- `internet_reach` with `reach`, `qre`, and `yt-dlp` if public research
  (GitHub, YouTube, Bilibili, RSS, web) is frequent.
- `skill_inventory` for an occasional read-only audit of installed skills.
- `phone_app_operation`, `guide_capture`, and `retro_web1_anime_ux` are
  situational: phone testing, screenshot guides, and one maintainer's
  Web 1.0 anime taste.
- `ast-grep`, `tokei`, and `hyperfine` only for the coding tasks that call
  for structural search, code statistics, or benchmarking.

### Full install

Clone the repository, copy the skills into Muse's custom-skills directory,
copy the wrappers into `~/workspace/tools/bin`, then install upstream tools:

```bash
git clone https://github.com/AtuyNee/awesome-muse-toolkit.git
cd awesome-muse-toolkit

mkdir -p ~/workspace/custom-skills ~/workspace/tools/bin ~/workspace/methods
cp -R skills/context_budget skills/internet_reach skills/skill_inventory skills/active_learning skills/retro_web1_anime_ux skills/phone_app_operation skills/guide_capture \
  ~/workspace/custom-skills/
cp tools/bin/ctx tools/bin/lp-fetch tools/bin/reach tools/bin/skill-inventory tools/bin/method-registry tools/bin/qre tools/bin/guidecap \
  ~/workspace/tools/bin/
cp tools/install-cli-tools.py ~/workspace/tools/
chmod +x ~/workspace/tools/bin/* ~/workspace/tools/install-cli-tools.py

~/workspace/tools/install-cli-tools.py
export PATH="$HOME/workspace/tools/bin:$PATH"
reach doctor
skill-inventory
method-registry list
```

Notes:

- `ctx` expects context-mode at `~/workspace/tools/context-mode/package` and
  stores its index under `~/workspace/context-mode/data`.
- `lp-fetch` expects the Lightpanda binary beside it in
  `~/workspace/tools/bin`.
- `reach` uses `yt-dlp`, `lp-fetch`, and `ctx` from the same bin directory.
- `qre` is API-first for repository discovery; use `lp-fetch` for public
  JavaScript pages without an API.
- `method-registry` stores data in `~/workspace/methods/registry.jsonl`.
  See [`examples/method-registry.jsonl`](examples/method-registry.jsonl).

## Design principles

- **Optimize, do not burden.** A complementary tool does not need to become
  the main route.
- **Public and official routes first.** Connectors, browser, and social search
  stay primary where they already work.
- **No cookie copying.** Login-only channels are parked until there is an
  explicit burner-account decision.
- **Aggregate before reading.** Large raw output belongs in a local index or a
  script, not in the model context.
- **Honest evidence.** File size is not token usage, unknown usage stays
  unknown, and local benchmarks are reported with their sample and date.
- **Credit upstream work.** Adaptations name the original project, what was
  borrowed, what was changed, and what was deliberately not adopted.

## Benchmarks and evidence

Local measurements and test notes are in [docs/BENCHMARKS.md](docs/BENCHMARKS.md).
They are evidence from one Muse VM on 2026-12-19, not universal claims.

## Maintenance rule

This index is synchronized once per day with the Log resource Muse batch, not
after every small change. During the day, managed skill/tool changes are queued
in that log. At day rollover, the batch updates `toolkit.json`, this README,
and `CREDITS.md` as needed, runs the maintainer-only sync script, audits for
secrets/private data, runs tests, makes one commit/push, and verifies CI:

```bash
scripts/maintainer/sync-from-muse.py
python -m unittest discover -s tests -v
```

Visitors do not need `scripts/maintainer/sync-from-muse.py`; it only copies
managed skills/wrappers from the maintainer's Muse workspace into this public
index. Private/account-specific resources, system skills, secret material,
browser state, and upstream binaries do not belong in this index.

## Credits and licenses

Original skills, wrappers, installer glue, and documentation in this
repository are MIT-licensed. Upstream projects keep their own licenses and are
credited in [CREDITS.md](CREDITS.md). In particular, Lightpanda is AGPL-3.0 and
context-mode is Elastic-2.0; neither upstream codebase is vendored here.
