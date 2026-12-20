# Benchmarks and test evidence

All measurements below were observed on one Muse Linux VM on 2026-12-19.
They are local evidence for the adaptation decisions, not universal claims
about the upstream projects.

## CLI tools

On a subset of the Muse workspace, using hyperfine with one warmup and five
runs:

- `fd` listed 15,957 files in about 74.9 ms on average.
- `rg` searched a keyword across the subset in about 1,034 ms on average.
- `tokei` recognized 9,414 files and about 2.535 million lines in about
  1,264 ms on average.

The workspace contained many generated files, so these numbers should not be
treated as a general project benchmark.

## Lightpanda vs Chromium headless shell

Hyperfine, one warmup and five runs. Lightpanda returned Markdown with settled
waiting; Chromium headless shell returned DOM HTML.

| Page | Lightpanda | Chromium headless shell |
|---|---:|---:|
| Example | 572 ms / 24.9 MiB | 797 ms / 106.2 MiB |
| JavaScript demo | 1,007 ms / 23.9 MiB | 1,880 ms / 106.0 MiB |
| Hacker News | 829 ms / 24.7 MiB | 1,071 ms / 106.4 MiB |
| React `useEffect` docs | 630 ms / 21.7 MiB | 2,841 ms / 115.8 MiB |

In this sample Lightpanda was about 1.3–4.5x faster and used about
4.3–5.3x less memory. That justified it as a complementary public-page
browser, not as a replacement for Muse's cloud browser, Secure Vault login,
takeover, visual QA, or sensitive signup routes.

## context-mode adaptation

Synthetic local test data:

- A 511 KB JSON file with 5,000 records was aggregated into a 76-byte answer.
- A 1.85 MB / 20,000-line log was aggregated into a 242-byte answer.
- A 442 KB document was indexed as 200 chunks; needle searches returned the
  correct chunk.
- Across the synthetic run, about 2.2 MB of raw output became about 3.5 KB
  returned to context, i.e. about 99.8% of raw bytes kept out. This is not a
  claim about total session tokens or cost.

Important limit: `ctx execute` is host execution, not a security sandbox.

## Agent-Reach adaptation

Agent-Reach 1.6.2 was tested in an isolated venv and temporary HOME:

- Doctor/channel listing worked.
- GitHub search, V2EX hot, and Bilibili hot succeeded.
- The web channel hit an HTTP 429 from its hosted reader route.
- YouTube timed out upstream because yt-dlp's certifi bundle did not include
  the VM egress proxy CA.

The Muse adaptation uses yt-dlp with `--compat-options no-certifi` so system
CA configuration is honored. After that change, YouTube search, metadata, and
subtitle extraction succeeded. One tested subtitle track was 57,380 bytes of
VTT and cleaned to 6,232 bytes of text, which could be indexed into `ctx`.

Login-only channels were not tested with real accounts and remain parked.

## Skill inventory adaptation

The upstream inventory script ran read-only, but it did not read Muse
`skill.yaml` metadata and therefore misread custom-skill descriptions.

After adaptation, the local inventory reported:

- 65 local skills: 59 system and 6 custom.
- 342 catalog config entries.
- 63 green and 2 yellow health flags.
- No overlap candidates at the chosen threshold.

Usage remained `unknown` because no real invocation log was supplied.
