---
name: handoff
description: Snapshot the current session into a resumable handoff file so a fresh session can pick up without losing context. Captures the task, the user's own words, decisions, files and commits, PRs, running jobs, spend, environment changes, cleanup status, open follow-ups, and a "How to work" block (reply style, what worked, mistakes not to repeat) that the next session follows from its first reply. Routes the session's learnings to the right place itself. Invoke when the user says /handoff, "handoff", "save handoff", "wrap up this session", or "prep for a new session".
---

# handoff

One-shot session snapshot. Writes one markdown file that the next session loads (for example with a matching `resume` skill, or by reading it first).

## When

- Write a handoff only on `/handoff` (or the trigger words above), never on your own.
- Suggest one at a step boundary when context is near full or has compacted, never by the clock.

## Where things live

Pick one folder for handoffs, for example `<project>/.handoff/`. Always use an absolute path (a worktree cwd would hide a relative one).

| What | Where | Written by |
|---|---|---|
| Session state, in-flight work, decisions | `.handoff/YYYY-MM-DD-<role>-<topic>.md` | this skill (normal) |
| Long-lived reference handoff | `.handoff/keep/...` | this skill (keep), stays until moved to `archive/` |
| Consumed handoffs | `.handoff/archive/` | the resume step |
| Learnings (task lessons, facts, rules) | the skill that runs the task, memory files, or "Needs your call" | this skill routes each one (step 2b) |
| Approved backlog work | your backlog file | the working session, after approval; never this skill |

## Steps

### 1 · Name and folder: one question, then decide the rest

- **Role:** the name the session was started with (`claude -n <role>`). Unknown: pick it from the work.
- **Health:** derived from the friction points (step 2): none = green · 1-2 items = yellow · 3+ items or a reversed decision = orange ·
  the user said the session went badly = red. Write the reason in one line.
- **Ask first, before writing:** one question with two parts.
  1. "Name for this handoff?" with 2-3 short kebab-case topic suggestions from the last 10-20 turns, best first.
  2. "Normal or keep folder?" Normal (recommended) is archived once resumed. Keep stays until moved; recommend it only for long-lived reference (a plan many sessions reuse).
- If the user aborts, write nothing and stop.

### 2 · Collect (silently, verify each item this turn)

- **The user's own words (verbatim, never paraphrased):**
  - **Original ask:** the first substantive message of the session.
  - **Later re-statements:** every message that changed, narrowed or added to the goal, with time.
  - **Frustration quotes:** every correction ("you drifted", "not that", "I already told you"), with time and topic.
  Keep the most relevant ~15 lines; cut only repeats. The next session trusts these over any summary.
- **Task:** one plain paragraph in your words; where it differs from the user's words, theirs win.
- **Friction points:** items with 3+ corrections or attempts (same topic corrected 3+ times, a decision reversed 2+ times, the same file edited 3+ times
  without settling). Per item: what, count, time of last correction, exact quote, resolved or open. 1-2 corrections are normal; don't list.
- **Decisions:** one line each, with the why.
- **Worktrees this session used:** `pwd` plus every worktree path the session worked in. For each: repo, branch, `git status --short` count.
- **Commits:** per worktree, `git log --oneline origin/<main-branch>..HEAD`. Format `<repo> · <sha7> · <subject>`.
- **PRs:** list this session's PRs (`gh pr list --author @me --state all --search "created:>=<today>"`) plus every open PR it touched.
  Format `<repo>#<n> · <state/draft> · <labels> · "<title>"`. Note any "merge on green, or wait?" still unanswered.
- **Running jobs:** background jobs, watchers, tmux sessions, test databases, tunnels this session started (still running?).
- **Paid runs:** per job, spend approved vs spent, and any job still running.
- **Env context:** env file in use per repo · values changed (redact anything named `*_SECRET`, `*_KEY`, `*_TOKEN`, `*_PASSWORD`) ·
  flags flipped by command line and not in config · placeholders still in play. Write `_none_` under an empty sub-header.
- **Cleanup status:** worktrees and branches this session created, with PR state. Merged or closed: remove now (ask first if unsure) and record "removed".
  Open or draft: "kept, PR open". Before removing a worktree, check no other worktree links into it. Stop background jobs you started, or record why one must keep running.
- **Peers:** other sessions (by role) this session messaged or owes items to, with each open item. Leftover work a live peer owns goes to that peer directly.
- **Open follow-ups:** every proposed item raised in this session's replies that is still open (scroll back, don't rely on memory),
  plus approved items still to add to the backlog, plus any newer backlog or peer line on the same area (a newer word overrides the handoff's decisions).
- **Current state, next steps, open questions, non-obvious context, references.**
- **How to work (for the `🧭` block):** scroll the whole session, not memory.
  - **Reply style:** as the user has asked for it.
  - **Keep doing:** every approach the user praised or confirmed, with their words.
  - **Don't repeat:** every mistake this session made (corrections, misses you found yourself, wrong claims), each with the one rule that prevents it.
  - **Principles agreed:** every ruling on HOW to work (not product decisions), verbatim when possible.

### 2b · Route the learnings (no question; never make the user ask)

For each keep-doing, don't-repeat or principle, first search the skills, memory and rule files for its core idea. Then route it to ONE place, never a blind append:

- **Task lesson** (acts when a skill's task runs): back up that `SKILL.md`, add one line of at most 20 words where it acts; merge with an overlapping line.
- **Fact** (path, id, how-to, project state): append to the matching memory topic file with **Why** and **How to apply**.
- **Rule or hook** (every session, every task): list under "Needs your call". This skill never edits rule files, hooks or settings.
- **Replaces or conflicts with an existing line:** "Needs your call". Never drop or rewrite a rule silently.
- **Already there:** skip; if this session broke it anyway, add a one-line "repeat on <date>: <what>" under it.
- **Task-specific:** stays only in the handoff's `🧭` block.

### 3 · Write the file

- Absolute path, always. Check the folder exists first.
- Name `YYYY-MM-DD-<role>-<slug>.md`; add `-2`, `-3` if taken.
- Folder = the user's pick: normal or `keep/`.

### 4 · Confirm

```
✅ Handoff saved · <path>
Role <role> · Name <slug> · Health <color> (<reason>) · <normal|keep>
<N> decisions · <N> commits · <N> PRs · <N> follow-ups
Learnings: <N> in skills · <N> in memory · <N> already there · <N> need your call
Cleanup: <N> removed · <N> kept (PR open) · <N> jobs still running
Peers to tell at resume: <roles | none>
Next session: close this one, then `claude -n <role>` and resume
```

The last line always names the role, so two sessions never share a name.

## File template

```markdown
# Handoff · <role> · <topic> · YYYY-MM-DD

**Role:** `<role>` (start with `claude -n <role>`) · **Started from:** <one line> · **Where:** <machine> · `<worktree>` · branch `<branch>` · <clean|dirty>

## 🧭 How to work in this session (follow from your FIRST reply; never ask the user to repeat these)
Replies: <the user's style>
**Keep doing (the user liked these):**
- <approach> · "<user's words>"
**Don't repeat (last session's mistakes):**
- <mistake> -> <the rule that prevents it>
**Principles agreed:**
- <ruling on how to work>

## 🤝 Peers (message each its new name and forward these items)
- <role> · <open item>

## ⚠️ Session health
**Color:** green | yellow | orange | red · **Reason:** <one line or n/a>
### Friction points (3+ corrections)
- <what · N times · last at HH:MM · "exact words" · resolved|open>

## 🗣️ In the user's words (verbatim; these win over any summary)
**Original ask:**
> <exact first substantive message>

**Later re-statements:**
- HH:MM · "<exact words>"

**Frustration quotes:**
- HH:MM · "<exact words>" · about <topic>

## 🎯 What we were doing
<one paragraph>

## ✅ Decisions
- <decision · why>

## 📂 Worktrees, files and commits
- `<worktree>` · <repo> · `<branch>` · <N uncommitted>
  - <sha7> · <subject>
  - `path/file` · <change> · <committed|uncommitted>

## 🔗 PRs
- <repo>#<n> · <state/draft> · <labels> · "<title>" · <merge question pending|answered>

## ⚙️ Running jobs
- <job> · `<path>` · <running|stopped> · test databases: <names|none>

## 💰 Paid runs
- <job> · approved $<x> · spent $<y> · <done|running>

## 🌱 Env context
**Env in use:** <repo · file>
**Changed:** <repo · KEY=value | KEY=REDACTED · changed>
**Flags flipped by command:** <FLAG · value · env>

## 🧹 Cleanup status
- Removed: <worktree/branch · why>
- Kept: <worktree/branch · PR #n open>
- Still running: <job · why it must keep running>

## 📋 Open follow-ups
- <proposed item · context>

## 🚧 Current state
<where we stopped · what's half-done · what to be careful with>

## ⏭️ Next steps
1. <concrete action>

## ❓ Open questions
- <call for the user, or an external blocker>

## 🧠 Non-obvious context
- <traps · session-specific corrections · gotchas>

## 🔗 References
- Docs: `<doc>#<section>` · PRs: #n · Handoffs: `<file>.md`

## 🧠 Learnings routed (step 2b)
- Skill: <learning> -> <skill · section>
- Memory: <learning> -> <topic file>
- Already there: <learning> -> <where>
- Needs your call: <a rule or hook change, or a conflict with an existing rule>
```

## Never

- Write to rule files, hooks, settings, or the backlog file (list only; the user approves at resume).
- Save a learning without its **Why**, or a task-specific detail as a universal rule.
- Commit or push the handoff file.
- Say "saved" without the path confirmed on disk.
