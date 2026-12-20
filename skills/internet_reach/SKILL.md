# Reach public internet channels

## Route order

- Start shell work with `export PATH="$HOME/workspace/tools/bin:$PATH"`.

- Use Muse's primary routes first when they fit: `browser.search`, `browser.open`, `social.search`, and official connectors for Facebook, Instagram, Threads, and other connected services.

- Use `reach` for deterministic public gaps and structured output. Run `reach doctor` when channel/tool status matters. Do not dump the full doctor output into context unless needed.

- Use the public channels `reach github search|read`, `reach v2ex hot|node|read|user`, `reach bilibili hot|search|read`, `reach youtube search|read|subtitle`, `reach rss read`, `reach web read`, and `reach read <url>` for host-based routing.

- For a large subtitle/page/report, add `--index --source <label> --project <dir>` so full text goes to `ctx` and only metadata returns. Search it with `ctx search`.

- Keep limits small by default. Increase `--limit`, use `--full`, or fetch comments/replies only when the task needs them.

## Login boundary

- X/Twitter, Reddit site search, Xiaohongshu, LinkedIn/Boss site search, Xueqiu community data, and similar login channels are parked in `reach`.

- Do not copy browser cookies, extract sessions, reuse a primary account, or install a pile of third-party channel CLIs to bypass that boundary.

- A login channel needs a separate user decision about a dedicated burner account, account-ban risk, and where the session will live. Public search/browser routes remain available without that decision.

- Facebook and Instagram go through their Muse connectors first, not cookie-based scrapers.

## Evidence and limits

- A 403, timeout, CAPTCHA, or empty public result does not prove login is required. Report the observed route, time, and failure. Try one sensible public fallback, not a retry loop.

- Respect rate limits. When a backend reports rate limiting, stop that channel and use a different primary route or report the wait.

- Subtitle availability depends on the video's tracks. If no track returns, use authorized audio plus Gladia/transcription only when the task justifies it.

- Verify consequential claims from the source slice, not only search snippets or structured summaries.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Narrow a channel query with `--limit` and `--lang` before widening it. A small exact result beats a large noisy one that needs indexing.

- Use an RSS feed or a public mirror of the same source when a site blocks structured public reads.
