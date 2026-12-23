# Learn and retain verified methods

## Before proposing where something runs

- Inventory what the user already has before recommending a host, architecture, or new service. Check memory and the resource records for existing servers, hosting panels, domains, machines, quotas, and accounts, including unglamorous always-on hosting with small disk and bandwidth.

- Fit the design to those recorded limits or say plainly why an existing resource cannot serve. Small bandwidth or disk can still host the control plane while bytes, storage, or heavy work live elsewhere, so split the roles before rejecting a limited host. A proposal that routes around a resource the user already owns, without naming it, reads as forgetting their setup and costs trust even when the design is sound.

## When stuck

- Start shell work that needs the registry with `export PATH="$HOME/workspace/tools/bin:$PATH"`.

- First check memory, the method registry (`method-registry list`), installed skills, and connectors. Do not search externally for a method Muse already has.

- Separate technical blockers from user-only actions such as login, payment, identity verification, or a consequential choice.

- Research the most relevant reliable source first: official docs, upstream repo/issues, then independent audits or comparisons. Remove secrets, personal data, internal paths, and private identifiers from external queries.

- Evaluate source provenance, license, maintenance, permissions, cost, data flow, and fit with Muse's existing tools. Prefer adapting a concept into Muse's environment over installing a whole foreign system.

## Test without friction

- Reading, static inspection, and isolated tests with pinned versions, temporary homes, no login/cookie copying, and no system mutation may proceed within the user's existing authorization.

- Ask before permanent installation, account/login/session use, payment/trial, secret handling, global configuration changes, or destructive cleanup. Do not ask again for a decision already made.

- Verify the result against the user's actual scope. Report observed failures, timing, and limits plainly. A blocked route is not proof that the task is impossible.

## Retain and promote

- Record a method only after it works: `method-registry add <name> --problem ... --method ... --source ... --evidence ... --limits ...`.

- On successful reuse run `method-registry use <id>`. On a verified improvement run `method-registry improve <id> --note ...`.

- Run `method-registry promote-check` periodically. Counts are signals, not rituals: promote when reuse is real, triggers are clear, the workflow is stable, and a skill would reduce future work or context.

- A promoted method becomes a custom skill with `SKILL.md` + `skill.yaml`, an inventory check, and a Log resource Muse entry. Keep the registry row as the provenance/index record.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Stop and report the blocker with its evidence when two reliable routes fail the same way. A third route needs a new fact, not more retries.

- Run a smaller isolated test first when the full method needs an install, an account, or a configuration change to prove itself.
