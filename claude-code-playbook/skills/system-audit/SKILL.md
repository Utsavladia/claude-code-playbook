---
name: system-audit
description: Audit one whole system end to end (one feature area across every repo that touches it) against world-class engineering standards in 7 lanes (structure, clean and lean, reliability and scale, security and privacy, tests, outside-platform contract, operability), with fresh-agent verification, file:line proof on a frozen commit, and a graded report. Use when the user says /system-audit, "audit the X system", "is X solid / clean / well-tested / scalable", "anything unnecessary in X", or before a big rebuild. Not for one PR or diff (use a code review or revalidate).
---

# system-audit: is this system built the way a great team builds it?

Read-only. The audit finds and proves; it never fixes. Fixes go through the normal plan and PR flow after the owner picks.

**Why this shape:** a whole-system audit fails in three ways. It reads stale code, it confuses a deliberate decision with a defect,
and it reports agent claims nobody checked. Each step below closes one of those.

```
0 scope + freeze -> 1 map -> 2 seven lanes (parallel) -> 3 fresh verify
  -> 4 own spot-check -> 5 grade + report -> 6 summary + pick
```

## 0 · Scope and freeze

Post a plan card first (lanes, ETA, "read-only, no paid runs"). Then:

1. **Freeze the code.** Fetch each repo and record the audited commit per repo in the report (the integration branch, not a stale local checkout).
2. **Read-only copies.** One detached worktree per repo at the frozen commit: `git worktree add --detach <dir> <sha>`.
3. **Find every file.** Name search alone misses files, so do both:
   - names: `git ls-tree -r --name-only <sha> | grep -i -E '<system aliases>'` in every repo (migrations, scripts, docs, infra config and alarms too);
   - imports: from the system's home folder, who imports it and what it imports (one hop each way).
4. **Moving work.** List open PRs touching the scope (read each PR's file list; the list view truncates on busy repos).
   A finding an open PR already changes is tagged, not dropped.
5. **Decisions on record.** Deliberate decisions are inputs, not defects. Collect the area's decision records, plans and briefs.
6. **Real failure data is optional.** Production logs need the owner's yes (counts and ids only). Without it, say "code-only" in the report.

Evidence folder (durable, kept for the next audit): `docs/audits/<date>-<system>/` with `report.md` and `evidence/`.
Heavy work (test suites, type-checks, installs) stays off the laptop: read CI results for the frozen commit instead.

## 1 · Map (one agent)

Write `evidence/map.md`: modules and their one job, entry points (routes, webhooks, jobs, crons, AI tools, screens),
each flow end to end, tables with their writers and readers, outside calls, import direction and cycles,
file and test inventory with line counts. Every lane starts from it, so read it yourself before step 2 and send back anything vague.
Give every agent the same limits and the same standard text each run.

## 2 · Seven lanes (parallel, one agent each)

| # | Lane | The question |
|---|------|--------------|
| 1 | Structure and modularity | Does each part have one job, one owner, clean boundaries? |
| 2 | Clean and lean | Could a new engineer read it, and is every part needed? |
| 3 | Reliability and scale | Does it stay correct at 10,000 users, with retries, crashes, races? |
| 4 | Security and privacy | Are tokens, private data and other people's data safe? |
| 5 | Tests | Would the tests catch a real break, and only a real break? |
| 6 | Outside-platform contract | Does it follow the outside platform's own rules (version, limits, tokens, webhooks)? |
| 7 | Operability | Can we see it, alarm on it, switch it off and debug it fast? |

What each lane looks for (cite the standard you judge against):
1. **Structure:** one front door per module · import direction one way, no cycles · one owner per fact · no logic in wiring.
2. **Clean and lean:** dead code · duplicate copies of a rule · parts no real case needs · per-case branches where one general step would do.
3. **Reliability:** idempotent handlers · retries with backoff · crash between two steps · concurrent writers · unbounded loops or queries · timezone and period ids.
4. **Security:** secrets handling · token storage and refresh · authorisation on every route · private data in logs · deletion and erasure paths.
5. **Tests:** each promise has a test · fakes only at the outside edge · no test that fakes the value it checks · failure paths covered.
6. **Outside contract:** API version in use vs current · rate limits · webhook signature and re-delivery · token expiry · compare with the platform's live docs.
7. **Operability:** one log record per unit of work · alarms for each failure path · a kill switch · dashboards or queries that answer "what happened?".

Each lane writes `evidence/lane-<n>.md`: findings in the fixed format below, strengths, and a lane grade.
The same root cause in many places is ONE finding listing every place (fix the owner for the whole class).

**Finding format:** `ID · title · severity · file:line at the frozen commit · what is wrong · why it matters (blast radius) ·
the standard it breaks · the fix owner · whether an open PR covers it`.

## 3 · Fresh verify

Verifiers never wrote the findings: they get only the claims and the cited lines, and try to refute them.
Up to 4 verifiers: lanes 1+2 · 3+7 · 4+6 · 5. Verdicts: CONFIRMED · PLAUSIBLE · REFUTED, plus a severity change where they give a reason.
Drop REFUTED (keep a count). PLAUSIBLE stays, marked.

## 4 · Own spot-check

Re-open the top 2 High findings yourself at their file:line. For every High, check the decision records once more.
Name one other way to read the worst finding and check it. Agent claims are relayed claims until you open them.

## 5 · Grade and report

Severity (blast radius, in plain words):
- **High:** can lose or corrupt data, leak tokens or private data, send something wrong or unapproved, break many users at once,
  fail silently, or make every future change in the area risky.
- **Medium:** real cost to reliability or change speed with a bounded blast radius (logic that must stay in sync in two places,
  a failure path with no test, a job with no alarm).
- **Low:** clarity, naming, small leftovers.

Lane grade: ✅ meets the bar (no High, at most 2 Medium) · ⚠️ gaps (no High, 3+ Medium) · ❌ any confirmed High.
"World-class" overall only when every lane is ✅. A count is not a conclusion: say what each number proves.

`report.md` sections, in order:
1. Verdict (one line) and what was audited (repos, commits, file and line counts, lanes, findings verified and refuted).
2. Lane table: lane · grade · High/Medium/Low · the one-line reason.
3. Findings, High first, with the verifier's verdict.
4. Strengths to keep (what a great team would also do).
5. Fix plan: findings grouped by root cause, one owner each, ordered by blast radius, each sized S/M/L, tagged "covered by open PR" where true.
6. Calls for the owner: a decision that conflicts with a standard (decision · standard · your pick), and any fix that changes what a user sees.
7. Not checked.

## 6 · Summary

In chat: the verdict, a small table of the lanes not ✅ (worst first), the top 3 fixes in plain words, the report path,
then one question: which fix groups to plan first (your pick first, with the reason).
User-visible fixes and decision conflicts go in that same question, never decided by you.
Then clean up: remove the audit worktrees. Keep the audit folder.

## Never

- Fix, push or open a PR during the audit.
- Call a deliberate decision a defect. When a decision and a standard disagree, show both and let the owner decide.
- Report a finding without a file:line at the frozen commit, or a number without what it proves.
- Count linter-level style nits as findings. The audit is about design, correctness, safety and fitness.
