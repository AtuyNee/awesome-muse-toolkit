# Inventory and audit Muse skills

## Inventory first

- Start shell work with `export PATH="$HOME/workspace/tools/bin:$PATH"`.

- Run `skill-inventory` for the compact summary. Use `--json <path>` and/or `--md <path>` only when a durable report or panel needs the full list.

- The inventory is read-only. It understands Muse `SKILL.md` plus `skill.yaml`, distinguishes system/custom skills, counts catalog config entries, flags duplicates/missing metadata/large files, and lists overlap candidates.

- Report totals, health distribution, attention items, and overlap candidates. Do not paste the full skill list into chat unless the user asks for it.

## Honest health rules

- Usage is `unknown` unless measured from a real invocation log. File size and modification time are not usage or token consumption.

- Overlap scores are candidates for review, not proof of duplication. Compare triggers, workflow, tools, and safety boundaries before recommending a merge.

- Large `SKILL.md` files are a context-cost signal only when loaded. Do not label a system skill unhealthy solely for size.

- Never expose secrets from skill files. Report only whether a key/payment/account may be required when that is evident from public metadata.

## Cleanup and panel

- Cleanup is recommendation-only until the user confirms the exact list. Archive with a restore path before disabling/removing a custom skill. Never delete system skills.

- Build a visual panel/Space only when the user asks for one. Feed it from the JSON inventory, preserve user notes/stars across refreshes, and show added/removed/health changes on refresh.

- After adding or changing a custom skill, rerun the inventory summary and queue the verified change in Log resource Muse.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Read the few candidate skill files directly when the question is about one overlap pair. The full inventory is for catalog-wide questions.

- Search with `muse.skill_search` first when the question is whether a capability exists at all.
