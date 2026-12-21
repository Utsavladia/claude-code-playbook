---
name: revalidate
description: Validate a proposed plan, design, approach, PR or solution with a FRESH reviewer that never sees the session's reasoning. Blank-page best design first (cited standard), today's systems as inputs never limits, and what is wrong in the plan AND in every connected part that calls it, feeds it or constrains it. Returns all-green, or the gaps once plus the FINAL corrected design. Use before building any multi-step plan or new design, and when the user says /revalidate, "validate the design", "fresh reviewer", "is this the right design".
---

# revalidate

Solution-oriented audit. You give it an approach. It returns either "all green" or the corrected approach.
No decision menus. No repeated gap lists. No per-gap verdict labels.

## 0 · A fresh reviewer, always

The session that wrote a plan never validates it: its own reasoning anchors the review. So:

1. Write a brief file (scratchpad) with ONLY: the user's goal in their own words, the plan (path or text),
   the repos and the frozen commit to read, and the paths of any decision records.
   Never the session's reasoning, its preferred answer or its doubts.
2. Hand it to a fresh reviewer (a subagent, or a separate clean session) with "The reviewer's stance" below.
3. Re-open the reviewer's top 2 claims yourself before relaying them. Agent claims are relayed claims.

## The reviewer's stance

- **Blank page first.** Design the best solution as if nothing existed, from the current standard, cited
  (for agent products: Anthropic "Building effective agents" and the Claude Agent SDK docs, OpenAI Agents SDK, LangGraph,
  the outside platform's own docs; for other work, the standard of that field). Then compare the plan to it.
- **Today's systems are inputs, never limits.** An old system that pushes the plan into a worse design is itself a finding,
  with its fix, not a constraint to design around. Every old rule or flow the plan copies must earn its place: keep, replace or delete, with proof.
- **Connected parts:** list every caller, reader, writer, old copy, open PR and other session on the same files, tests and docs.
  Whatever is wrong THERE (a caller that relies on the flaw, a reader of a second copy, a constraint that forces a patch) is reported too.
- **For AI features:** the model reads meaning (no word lists or regex on user text) · tools give facts, one rules page says how to talk ·
  an approval runs exactly the saved action · code checks only must-nevers, by data · one owner per fact · proven on real data with the real model.

## Groundwork: before the plan, and checked again by the reviewer

Use this twice: as the checklist while writing the plan, then in the reviewer's brief. The plan holds it as a
`## Groundwork` table (Question | Answer | Proof), one row each, no empty cell. "Not known yet, because ..." is an answer.

1. **The problem, in plain words:** one sentence a user would understand, then today / what we built / where we go, each with a number.
2. **Real data first:** what production shows about size, mix and how often it fails (read-only, counts, full history; say the period).
   Test cases follow that mix. No data: say so, and what would give it.
   Replacing a part with a long history of fixes? Learn from them: group the old fixes by reason, turn each real failure into a test case,
   keep half sealed, run old and new on the same cases with the pass mark written first.
3. **The whole flow, from its very first step:** start where the thing enters (a request, a tap, a webhook), not where your module starts.
   At each step: what is dropped, delayed or sorted out before the next one sees it? A test sample taken after a filter can't see what the filter lost.
4. **What else uses the part we replace:** every reader, and what a person would lose. Each gets: moved, rebuilt, replaced or deleted, where, when.
5. **Is each part needed now?** Must for this release, later, or never (see "Is it even needed?").
6. **Who else decides:** owners of the touched areas, what they last wrote, their open PRs on the same files, and whether they agreed.
7. **People's private data:** read the privacy rules before touching real messages. Software may read them in production and return counts;
   nobody reads them by hand unless their owner said yes.
8. **Where testing stops:** the few checks left, each with a pass mark and a spending limit, set before the first run.
9. **After the release:** which free signals show a wrong result, who sees them, and how a real failure becomes a test.

## Right place first: every job, before every rule

A plan checked rule by rule ("same as today?") can pass and still put a job in the wrong place. So review job by job first:

- **Job table, one row per job the plan does** (a job is a verb: asks, stores, sends, alarms, words a message; never a file or a rule):
  who should own it from a blank page · who already does it today (search by what it does, not by name; file:line) · copied from where ·
  keep, move, merge, delete or redo. A job with a second owner is a gap even when both give the right answer.
- **A part that gets switched off so the plan's own version runs** is a duplicate until proven better. List every "replaces", "instead of",
  "skips for", "off for these users", and say why the existing one wasn't used or fixed.
- **Every existing table the plan writes to:** what one row was made to mean, and its unique keys, against the busiest real case.
  A workaround value, a nullable key or a blocked migration means the wrong table.
- **Walk one action end to end.** For each thing the plan does for a person (a send, a booking, a delete), one row per step:
  drafts it, shows it, asks, hears the answer, keeps the answer, checks it, does it, tells them. For each step: the one owner from a blank page ·
  who does it today · who does it in the plan. A step the plan builds that another layer already does is a second copy: name the copy to delete.
- **"Same as today" is not a reason.** Each such line says why it is also the best, or it is a gap.
- **Fact, decision or neither:** the module knows and does; the agent thinks and talks. A fact or an action stays in the module,
  a decision or wording is the agent's, and what is neither gets deleted.
- **Saved is not done until the person hears it.** Follow each new fact to the very message the person gets.

## Is it even needed? Every part, the reviewer's own included

Ask "what can go?" first. A fix deletes before it adds; an addition names the real case it needs. A rare and harmless case is one noted line, never built.
Every part that stays or gets added (table, column, job, check, alarm, setting) passes:

- **A real case needs it:** name it (a real failure, a decision, a listed situation). None: cut.
- **The case is right:** what would a sensible person do there?
- **Not already there:** which record, message, lock or job already holds it, and can it be read again or derived when asked?
- **The smallest form:** a column before a table, a read before a saved copy, a rule before a job.
  What keeps a copy fresh (sweeps, nightly checks) counts against it.
- **What breaks without it,** in one line. Nothing: cut.

The reviewer's own proposals go through the same five lines before they are returned.

## Every connected area gets its own verdict

The plan is judged together with everything around it, never inside the old system's limits:

- **Area table, one row per area the plan touches** (whatever feeds it, calls it, reads it, writes its data, sends for it, tests it,
  or is waiting in an open PR): what it does for the plan · what is wrong or patchy in it today (file:line) · what it should be from a blank page ·
  verdict: fine, fix, clean up or redesign · when: before this plan, with it, or right after.
- **Every workaround in the plan points at an area.** A bridge, a special case, a copied rule, a "because today's X can't": name the area that
  forces it and the fix there that makes the workaround disappear. A workaround with no such row is a gap.
- **Two designs, side by side, in a few lines:** the plan inside today's limits, and the plan if those areas were fixed.
  Say what the second saves and costs, and pick.
- **"Out of scope" is a decision, not a silence:** each area left as it is gets a reason and its own line on the later list.

## Fixed rules: keep or move

Sweep the plan and code for rules written in code. A rule is a finding if any of these is true:
- **It reads words:** its input is text a person wrote, or something standing for it (a name, a free-text field).
- **It writes words:** its output is text a user will read (labels, names, templates).
- **It guesses:** it picks an item, a step or a name that needs judgment, with no quoted decision behind it.
- **A string doubles as a flag:** a stored string means a fact, like "none".

Three probes: would it answer differently if the same message were worded another way or in another language?
Would a careful person need judgment? Does it pick something without a quoted decision? Any yes is a finding.
Its home is a field the AI reader returns (with its quote), or the agent's own words guided by one rules page.

Code keeps a rule only when it does arithmetic or a lookup over facts the system holds · enforces a limit with a quoted decision ·
is a safety must-never that only refuses and errs safe · checks that the AI's quote or figure is really in the message.
"As today" is never a reason. Standard: Anthropic "Building effective agents" (fixed code paths for well-defined tasks; the model directs
where flexibility is needed).

## One general step, one owner

- **No per-case handling.** A branch, field, list or rule that serves one kind of input is a finding when one general step at the right place
  covers it. A list of failing cases is grouped by cause into the fewest general steps before any fix is planned, each step with its one owner,
  what it deletes and one case it does not cover. Codes that mean the same fact merge into one.
- **One owner per fact, across modules.** The same fact decided, listed, re-read or queried raw in two places (two stop lists, a second user store,
  another module's SQL on this module's table) is a finding. Name the owner; everyone else reads through its front door.
- **Every check earns its place.** Keep: must-nevers re-checked right before an irreversible action. Cut: a second check of the same thing,
  a check no real case reaches.
- **Ask the decider only when no general rule settles it.** Test each open call against the decisions already made; apply those, quoted.
- **Tool results an AI reads are facts it can act on** (what happened, why, what clears it, what it can do now), never an opaque code.

## Every AI call and every hand-over, proven live

Tests with hand-made AI answers can pass while the real flow fails. So:

- **AI call table, one row per call in the flow** (search every client call, not the plan's list): its one job · longest real answer vs its limit ·
  what happens on cut off, refused, malformed, API error · who reads each answer field · time (median, 95th percentile, slowest) and price, measured.
  An empty cell is a gap.
- **Nasty inputs:** empty, huge, many open items, text that gives the AI orders. Whatever is cut off is marked, never silent.
- **What breaks it:** a service down or slow · two requests at once · a crash between two steps · the same thing delivered twice.
- **What can stop it:** list every check that stops or drops something. Only a must-never stops an action; the others mark, ask or let the agent reword.
- **No live run, no pass.** A new or changed prompt, answer shape or limit is judged only with a small real-AI run on real-shaped input.
  An enforced shape is sent once to the live API first: it can refuse a shape that fits every written limit.
- **One call, one job.** A call that got new jobs, a form repeated per item, or an answer that grew while its limit stayed is a finding.
- **No case-wise fixes: a missed case becomes a test, never a rule.** A new line in a prompt or code for one failing case is a finding.
  Add the case to the tests, find the cause (unclear meaning, missing fact, code fault), fix that once for the whole class.
  Standard: Anthropic "Demystifying evals for AI agents" (failures become test cases) and "Effective context engineering" (no laundry list of edge cases).
- **Ask each fact once.** The same field in two places, two instructions that disagree, or a field nobody reads is a finding.
- **Nothing ends in silence.** List every path where the flow files nothing. "The AI said no" is never the same outcome as "we could not read the AI".
- **Walk the joints with many, not one.** Send one input holding two and three items through the real caller, end to end.
- **Compare with today's numbers.** Same cases, old way and new way, real AI, the pass mark written first, the version frozen.
  Give today's system everything it has in real life, and let a fresh reviewer check the scoring before the result is told.

## Module edges: plugs, approvals, stops, release

- **Plugs, not imports** (ports and adapters). Each module declares the few plugs it needs. Start-up wiring, in one folder, only connects plugs
  to real parts. A rule or query inside wiring is a finding. Neither module imports the other's insides.
- **An approval belongs to the action it approves.** The queued action carries its own yes (who, when, exactly what it covers) in the same save
  as the queueing. Re-check only must-nevers right before the irreversible step.
- **One shared stop list, asked live.** No copies under any name. A stop found at any moment takes one general path (wait, retry, tell and ask again).
- **No side-by-side guards.** A check that exists only because old and new run together for different users is patchy.
  Prefer: prove first, release to all, remove the old in the same release. If a switch is needed, it lives at one start-up point.
- **Borrowed old code hides old rules.** Before reusing an old function, read it for hidden rules; else move the job into its owner.
- **Connected areas: whole view first, owner validates.** A finding in another area is checked with its owner before any fix.
- **Ask yourself before presenting:** Is this patchy? Whose job is this? Is it a special case of a general step? Does it exist only for a temporary state?

## Design reviews: every artifact, against the live standard

- **Open the standard live, this run** (web pages, with the date read); never from memory. Cite each in one line.
- **Target design first:** draw the best design as if nothing existed; then show the plan's delta from it.
- **Every artifact of an agent product,** each as "the standard's way (cited) vs the plan", only those the plan touches:
  loop and model (step limit, cost and latency budget) · rules page · tools (one job each, when / when-not, idempotent) ·
  facts and state (one owner, derived not copied) · memory and context · approvals · must-never checks ·
  data model (expand then contract, deletion paths) · outside platforms (version, limits, webhooks, re-delivery) ·
  evals and proof · observability (one record per turn, alarms, a kill switch) · failure paths (retries, idempotency, crash mid-way) ·
  rollout (old to new, the old path deleted, never two live writers) · structure (one front door per module).
- **Key choices with a real trade-off** (design, tech, data) go to the decider as 2 or 3 options, your pick first with why.
  Fixes inside an approved direction get one final solution.
- **Big designs** (multi-PR or a new module): two fresh reviewers in parallel, one on the target design, one hunting what is wrong in connected parts.

## What it does

1. Read the proposed approach (PR, diff or plain-English plan).
2. Compare it against the sources of truth (decision records, the spec the ask names) and the existing code.
3. **Everything aligns: return all-green.** Nothing else.
4. **Gaps exist: list the current gaps ONCE, then the FINAL corrected approach with green ticks.** The corrected approach is the answer;
   the user can revalidate it next.

## Output format

### Case A: approach is clean

```
✅ All green

  ✅ Requirements       · <one-line receipt>
  ✅ Fit vs blank page  · <one-line receipt>
  ✅ Ripple             · <one-line receipt>
  ✅ Reliability        · <one-line receipt>
  ✅ Edge cases         · <one-line receipt>
  ✅ Over-engineering   · <one-line receipt>

No gaps. No fixes required.
```

For a PR, then ask: "Merge on green, or wait?" with your pick first. Never merge yourself.

### Case B: approach has gaps

```
Current approach: gaps

  · <gap 1, one plain line>
  · <gap 2>

Final solution (revalidate this next)

  ✅ <corrective step 1: the WHAT, plain>
  ✅ <corrective step 2>

  Wrong elsewhere (connected areas: owner, verdict, when)
    - <caller / reader / old system · what is wrong · the fix>

  Decider's calls (only user-visible changes, or a decision that conflicts with the standard)
    - <the call · the standard · your pick>

  Notes:
    - <verbatim quote from the decision record that anchors the solution>
    - <existing primitive to reuse, or file:line>
    - <migration / rollback / idempotency concern>
```

Rules for the "Final solution" block: every step gets a green tick; no "should" or "maybe"; one plain line per step;
receipts (quotes, file:line) go in Notes. Never re-list the gaps after showing the solution.

## What it does NOT output

- No verdict labels (ship / revise / block), no tiers.
- No decision menu at the end (the one exception: a real design trade-off gets 2 or 3 options).
- No per-gap icons or "Fix in this PR? Yes/No" columns.
- No scored table.

## The 7 dimensions (checked internally; they surface only as receipts or gaps)

1. **Source alignment:** locate the raw decision or spec line, compare verbatim.
2. **Requirements fit:** the requirement list for this task.
3. **Fit after the blank-page design:** what of today's code earns its place; a neighbour that would bend the design is a finding with its fix.
4. **Ripple:** every place with the same purpose (callers, consumers, duplicated formulas), each must-align or independent.
5. **Reliability:** crash-safe, idempotent, rate-limit-safe, concurrent-safe.
6. **Edge cases:** empty, null, concurrent, timezone, rollback, migration order.
7. **Over-engineering:** no premature abstraction, unused knobs, or retries on trivial paths.
   Red flags: "a workaround column", "wrap it in try/catch", "a flag to gate this", a helper extracted for one use.

## Checks by change type (run every one that applies)

- **AI prompt, answer shape or limit:** the AI call table and the small live run above.
- **Any change:** what can crash and how it recovers · limits and backoff · safe mid-deploy · idempotent · rollback lever · observability signal.
- **Time-period ids** (cycle, billing, bucket): one anchor helper for writer and reader, in the user's timezone, never UTC by default.
- **Cron, spend or date-in-SQL code:** a live probe on a real local database; unit tests miss driver bugs.
- **Flag rollouts:** read the rollout gate; the metric must hold fleet-wide before the read flip. Caps fail closed on "config missing" and "0".
- **Data fixes:** ship each fix with its data step (backfill, old rows, cache key) and its one-time cost.
- **Sends:** say "sends are safe" only after tracing the real send path; a set env var proves nothing.
- **Schema:** consistent naming, both timestamps, indexed foreign keys with explicit ON DELETE, CHECK constraints, additive-only migrations.
- **New write path:** a table of column type and constraint vs every runtime value (a type checker passes floats into integers).
- **External contract or cross-service shape:** a name/key table against the live docs; unreachable docs block.
- **New or changed route:** call it on the booted stack with real headers and auth.
- **Changed log line, field or rate:** grep metric filters and alarms for it.
- **New blocking test or guard:** list open PRs touching its files whose CI predates it.

## Rules during the audit itself

- Verify by reading real code; PR-body claims are not proof.
- A test that fakes the very value it checks proves nothing; go through the real door.
- Dry-run against real state; open every file you cite.
- Adversarial pass: list what could still be false; check the top 2. Name 1 or 2 other ways and check them.
- All-green on the first pass: look harder; passes 2 and 3 matter most then.
- Scope claims ("only X uses this"): open callers, imports and the WHERE clause; use the widest grep.
- A count is not a conclusion: say what a number proves and what it doesn't.
- Every specific claim ties to a file:line. If you can't verify, say "unknown" (a gap line); never guess.
- Every green-tick step is an executable action, not a suggestion.

## When to invoke

- While writing any multi-step plan (fill the Groundwork table first) and before building it.
- After a worker session says "done" and you want independent verification.
- Before merging a PR that touches a launch-critical invariant.
- Any time you want "is this the right approach?" answered concretely.

Not for trivial one-line changes, brainstorms with no proposal yet, or documentation-only PRs.

## Invocation

```
/revalidate
<paste the approach: PR URL, diff, plain-English plan>
```

If the source of truth isn't obvious, ask for it once, then proceed.
The re-validate loop: approach A returns gaps and solution B; apply B and run again; repeat until all-green.

## Anti-drift

If the output starts drifting into a score table, a "Verdict: ship", a decision menu, per-gap Yes/No columns, tier labels,
or listing the same gap again inside the solution: stop and return to the shape.
The shape is: **either all-green with receipts, or (current gaps, final solution with ticks, notes with receipts).** Nothing else.
