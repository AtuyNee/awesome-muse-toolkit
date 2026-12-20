# Keep large output out of context

## Choose the smallest sufficient route

- Start shell work that needs these tools with `export PATH="$HOME/workspace/tools/bin:$PATH"`.

- Use ordinary targeted reads/searches first when the needed slice is already known: `rg`, `fd`, `ast-grep`, file line ranges, `jq`, or a short script that prints only the answer.

- Use `ctx` when raw output is likely to exceed about 16 KB, when a command/log/JSON/diff/page must be searched repeatedly, or when only an aggregate is needed. The raw output stays in the local SQLite FTS5 index under `~/workspace/context-mode/data`. Only capped stdout enters context.

- Use `lp-fetch` for public JavaScript-heavy pages when Markdown, structured data, or a semantic tree is enough. It is a complementary browser, not the main browser.

- Keep the cloud browser for login, Secure Vault, takeover, purchases, visual QA, and bot challenges. Keep Chromium local plus the verified proxy route for sensitive signup. Do not use Lightpanda for those routes.

## Aggregate before reading

- Prefer code that computes the answer over dumping data. Print counts, extrema, top-N, exact matches, hashes, and a few examples. Do not print whole files, arrays, logs, DOMs, or API responses.

- Run noisy commands through `ctx shell --project <dir> --intent '<what is needed>' '<command>'` or `ctx execute --project <dir> --language <runtime> --code '<script>'`.

- When a raw dump is unavoidable and the needed part is known, add `--search-intent`. The wrapper suppresses the upstream tail for large output and appends the indexed intent search.

- Use `ctx batch --project <dir> --command '<cmd>' --command '<cmd>' --query '<term>'` for several related commands whose full output may be needed later.

- Treat `ctx execute` as host execution with the same authority as shell work, not as a security sandbox. It does not grant permission, bypass approvals, or make an unsafe command safe.

## Index and retrieve exact slices

- Index a large document, log, generated report, or public page once with `ctx index --project <dir> --source <label> <path-or-url>`, then retrieve with `ctx search --project <dir> '<query>'`.

- For a large public page, prefer `lp-fetch --index --project <dir> --source <label> <url>`, then `ctx search`. Use `--show-bytes` only when a small head preview changes the next decision.

- Search results are retrieval aids, not proof by themselves. Open or print the exact source slice when wording, numbers, code, or a consequential decision depends on it.

- Never index secrets, credential files, browser profiles, cookies, tokens, private keys, `.env` files, or raw account data. The wrapper blocks common sensitive paths. Do not override that guard for convenience.

- Purge indexed material when it is synthetic, stale, sensitive, or no longer useful: `ctx purge --project <dir> --source <label>`. Session/project purge requires `--yes`.

## Use Lightpanda within its limits

- Default to `lp-fetch <url>` for capped Markdown with settled waiting and telemetry disabled. Use `--dump structured_data` for metadata/JSON-LD, `--dump semantic_tree_text` for interactive structure, `--selector` for one region, and `--strip clutter` when page chrome dominates.

- Use `--out <file>` when the full dump must be preserved or processed by a script. Use `--index` when it will be searched. Avoid `--full` into context unless the complete page is genuinely needed and small enough.

- Add `--obey-robots` for bulk crawling. Respect rate limits and site terms. Do not use Lightpanda to evade access controls or bot protection.

- If content is missing, still loading, layout-dependent, or behind a challenge, fall back to the ordinary browser route instead of retrying Lightpanda repeatedly. Report the observed failure and time when it affects the result.

## Report compactly

- Lead with the result, then the evidence that changes confidence: raw bytes, returned bytes, counts, exact matches, version, and observation time when relevant.

- Do not claim upstream benchmark percentages as local savings. Local `ctx stats` counts indexed/raw output kept out, not total session tokens or cost.

- Keep code, commands, paths, numbers, negations, and error text exact. Use full sentences for security warnings, irreversible actions, ambiguity, or user confusion.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a large job into per file or per section passes when one aggregate would hide which part produced an outlier.

- Sample a large source and expand only the promising part when a full index would cost more than the answer is worth.
