# Claude Code playbook

Skills and hooks I use to build with Claude Code at a high engineering bar.

Plain files. Copy what you want, change what you like.

```
claude-code-playbook/
├─ skills/
│  ├─ revalidate/SKILL.md     check a plan with a fresh reviewer
│  ├─ system-audit/SKILL.md   audit a whole system, read-only
│  └─ handoff/SKILL.md        save a session so another can resume
├─ hooks/
│  ├─ heavy-run               one heavy job at a time, memory-capped
│  └─ reply-format-note.py    keeps replies short
└─ examples/settings.hooks.json
```

## Skills

### revalidate
- **What:** A fresh reviewer, who never sees your reasoning, checks a plan, design or PR.
  It designs from a blank page first, then judges the plan and every connected part.
  You get "all green", or the gaps once plus the corrected design.
- **Why:** The session that wrote a plan is anchored by it. A fresh reader finds what you stopped seeing.
- **Use when:** before building any multi-step plan, or when you ask "is this the right design?".

### system-audit
- **What:** A read-only audit of one whole system in 7 lanes: structure, clean and lean, reliability,
  security, tests, outside contracts, operability. Findings carry file:line proof on a frozen commit,
  are re-checked by fresh agents, and end in a graded report.
- **Why:** Whole-system reviews usually read stale code, call decisions "defects", or trust unchecked claims.
- **Use when:** before a big rebuild, or when you ask "is X solid, clean, well-tested?".

### handoff
- **What:** Writes one file that captures a session: your own words, decisions, commits, PRs, running jobs,
  open follow-ups, and a "how to work" block. The next session reads it and carries on.
- **Why:** Context is lost at the end of a session. Your corrections should not be.
- **Use when:** you wrap up a session or context is nearly full.

## Hooks

### heavy-run
- **What:** A shell wrapper for heavy local jobs (builds, tests, video). One job at a time across all
  sessions, low priority, and stopped if it passes a memory cap (default 6 GB) or free memory runs low.
- **Why:** Several parallel agents can start several heavy jobs and freeze a laptop.
- **Use when:** `heavy-run npx tsc --noEmit`. Settings: `HEAVY_MAX_GB`, `HEAVY_MIN_FREE_PCT`, `HEAVY_WAIT_MAX_SEC`.
  macOS only as written (reads `sysctl kern.memorystatus_level`); change `free_pct()` for Linux.

### reply-format-note.py
- **What:** A Stop hook that measures Claude's last reply (lines, line width, diagrams drawn with only words
  and arrows). If it is too long, it saves a one-line note. A second hook mode (`--show`) hands the note to
  Claude at the start of your next message. It never blocks.
- **Why:** Rules in a rules file fade over a long session. A small measured nudge keeps replies short.
- **Use when:** you want short replies. Limits: `REPLY_MAX_LINES` (10), `REPLY_MAX_WIDTH` (60).

## Install

```bash
git clone <this repo> && cd claude-code-playbook

# skills
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/

# hooks
mkdir -p ~/.claude/hooks ~/.claude/bin
cp hooks/reply-format-note.py ~/.claude/hooks/
cp hooks/heavy-run ~/.claude/bin/
chmod +x ~/.claude/hooks/reply-format-note.py ~/.claude/bin/heavy-run
```

Then merge `examples/settings.hooks.json` into `~/.claude/settings.json`
(add its `Stop` and `UserPromptSubmit` entries to any you already have).
Optional: put `~/.claude/bin` on your `PATH` to call `heavy-run` directly.

Skills run as `/revalidate`, `/system-audit` and `/handoff`.
Adjust the handoff folder and the repo-specific steps to your own setup.

## License

MIT
