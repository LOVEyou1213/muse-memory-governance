# Memory Governance

## Keep the resident layer small

- Keep one line per durable topic in the resident memory file.
- Put dates, evidence, file paths, and long history in a topic file.
- Link the resident line to its topic file so detail loads on demand.
- Rewrite a resident line when it needs a second sentence to stay true.
- Split the topic file instead of growing the resident line.

## Keep mistake-prevention lines resident

- Promote a rule to the resident layer when skipping it causes a wrong action.
- Write the rule as an action with its boundary, not as a story.
- Keep the story and evidence in the topic file.
- Demote the rule only after the user confirms the risk is gone.
- Review resident rules during weekly GC for stale scope.

## Write memory with provenance

- Record who said it, when it happened, and what evidence supports it.
- Separate observation, inference, and user decision.
- Mark uncertainty in the line instead of smoothing it away.
- Replace superseded facts in the resident layer.
- Add a dated correction in topic files instead of rewriting history silently.
- Keep secrets, passwords, one-time codes, card numbers, and government IDs out of memory.

## Read detail on demand

- Search memory before assuming a preference, decision, or open task.
- Open the topic file when the task touches that topic.
- Read enough context to see dates and current status before acting.
- Treat a summary as a pointer, not as proof.
- Update the topic file first, then refresh the resident one-liner.

## Run weekly GC as proposals only

- Audit resident size, topic size, stale dates, expired items, and closed work.
- Propose keep, shrink, archive, or delete for each candidate.
- Show the reason and the exact line or file affected.
- Wait for the user to approve deletion, archiving, or resident rule changes.
- Apply approved changes, then re-audit and report the new size.
- Never delete memory silently to hit a size target.

## Measure injection honestly

- Count resident characters separately from topic characters.
- Report both numbers and the date measured.
- Compare against the same memory set before and after restructuring.
- State the measurement scope beside any percentage.
- Do not promise another user the same reduction.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
