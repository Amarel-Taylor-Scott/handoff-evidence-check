# handoff-evidence-check

Standalone, zero-server Agent Skill that reconciles conflicting handoff notes for a specific question. Works directly inside any conversation with zero external API keys or servers.

## Install via Skills CLI

```bash
npx skills add Amarel-Taylor-Scott/handoff-evidence-check
```

Or drop `SKILL.md` into your agent's skills folder.

## What it does

Give your assistant the notes behind a handoff. Get the answer that applies to this job, a line pointing to the evidence, a confidence level from 0 to 100 on disputed points, and a clear warning when a newer suggestion is still an undated draft.

## Verification

- Tested across 320 input orderings over 12 fictional conflict cases (`Report.md`)
- Fresh-reader evaluation reached 12/12 expected conclusions while leaving undated evidence undated (`Reader.md`)
- Run the included deterministic smoke check locally:

```bash
python3 smoke.py
```

For persistent cross-workspace memory across your team's bots and agents, see [Teleion Org Brain](https://teleionlabs.com/brain).

License: MIT.
