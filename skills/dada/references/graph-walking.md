# Graph walking: use the harness at full capacity, finish only when the graph countersigns

This file is the protocol behind Step 0a, Step 2e and the Step 4 walk certificate in SKILL.md. `frontier.py` computes who is reachable; `walk_certificate.py` proves nobody reachable was left undispositioned; this file governs how hard the harness is driven between those two mechanical acts, and names every shape an early finish takes so it can be recognised in the moment.

## 1. The closure rule (what the certificate checks)

`python3 skills/dada/scripts/walk_certificate.py --log DESIGN-LOG.md` exits 0 only when all of these hold, recomputed from `references/anchor-graph.md` against the log — never from the author's say-so:

1. The last Frontier table in the log has no OPEN row.
2. Every anchor one hop from a used anchor (outgoing, incoming or dotted) is dispositioned: a non-OPEN Frontier row naming it (node id in backticks, or its exact label), or a row in the Anchor Ledger. Used anchors are read from the Anchor Ledger and the Decision Records' `Anchors:` lines.
3. Every DEFERRED row carries a reason long enough to resume from (the certificate fails under 20 characters) and, in the log's own words, a resume trigger: what event, whose return or which later run type reopens it. A triggerless DEFERRED warns in the certificate and is a refusal in the reference (Step 2d): name the trigger or decline honestly.
4. Every TAKEN row names a move (`TAKEN (Mn)`) whose Decision Record heading exists in the log.
5. No candidate appears under two conflicting statuses; a backticked node id that is not in the graph fails loud, like `frontier.py`.

The certificate certifies graph closure (S1, S5) only. S2 and S3 cite `collect_panel.py` over the last WHOLE rounds; S4 cites its measured delta. Coverage — how much of the graph the walk chose to enter — is the panel's judgement and the Compliance Check must state the visited count the certificate prints and why the walk stayed in its region (mode, freeze, or brief). Closure is mechanical; coverage is argued.

Manual equivalent, where no script can run: perform the five checks above by hand against the graph file, paste the accounting (visited count, neighbours dispositioned per anchor, OPEN/DEFERRED/TAKEN counts) in the Compliance Check, and label it manual. An unrun certificate is a stop condition unmet.

## 2. Early-finish shapes, named

Each shape below has ended real runs early. Recognise it in yourself by name; the antidote is the Step 2 pass it tries to skip.

- **Quota substitution** — stopping at a move/round/step count, or padding to one. There is no move quota (Contract); round caps exist only where a run type table grants them, and a capped run is bounded, labelled, and hands over its Open frontier.
- **PASS halo** — a WHOLE round returning PASS treated as closure while the recomputed frontier still holds undispositioned neighbours. The panel judges the artifact; the certificate judges the walk. Both must pass.
- **First-pass completeness** — the first traversal feels finished because nothing visibly pushes back. The frontier is the pushback: recompute it (`frontier.py --check`) before believing the feeling.
- **Sub-agent return as done** — a severity of work delegated and its summary read as the move itself. A seat's return value is not its verdict (verdict-as-file, panel protocol); a spike agent's summary is not a Decision Record. Collect the file, write the record, then judge.
- **Waiting as exit** — ending the turn/reply while launched sub-agents or background jobs are still running, with nobody owning the join. Owned work is waited on in the turn that launched it (one long wait, not polling), or explicitly handed off in the log with its collection command. Silence from a monitor or agent is never success: waits cover failure signatures too.
- **Error as skip** — a failed tool, seat or probe silently dropped from the frontier instead of retried (bounded: three attempts, verdict-as-file first checked on disk), DEFERRED with a trigger, or recorded NOT REPORTED with the run left incomplete.
- **DEFERRED as disposal** — parking every hard candidate to empty the frontier. In an unbounded run a DEFERRED whose trigger is internal ("later", "if time") does not satisfy S1: take it, or decline it with a reason in the log. DEFERRED is for external triggers: the person's bound, a frozen element, an awaited asset or answer.
- **Prose-frontier drift** — the Frontier table updated only after panel rounds, so a mid-move cutoff loses the move's declared Frontier effect and the resume point with it. Step 2e: mark TAKEN and enter Frontier effects when the move starts.
- **Hand-listed and never re-derived** — frontier candidates listed by reading edge lines, with no later mechanical recomputation. Permitted as exploration; closure still requires the certificate (or its labelled manual equivalent) re-deriving the same set from the graph.
- **Tiny-seed shelter** — seeding so little that few neighbours are owed. The seed minimums in Step 1 stand, and the Compliance Check states visited coverage with its reason; a walk that stayed in one corner must argue the corner, not merely close it.
- **Tier-down** — shrinking the protocol because the harness is weak (no sub-agents, so no panel; no scripts, so no certificate) instead of running the fallback at full length and declaring what is unmet. Weak harness, same stop conditions, honest gaps.

## 3. Resume protocol (external-limit and bounded stops)

A forced stop is a checkpoint, not an ending:

1. Update the Frontier table and Anchor Ledger to this moment (Step 2e discipline makes this a small edit).
2. Paste `walk_certificate.py --log DESIGN-LOG.md --resume` output in the log: next candidates in priority order, graph-reachable candidates with no row yet, visited/open/deferred/taken counts.
3. Say the run is incomplete in the final reply, with the resume point named (first OPEN candidate in priority order) and the setting that would close it.

A successor session resumes, never restarts: re-read this skill, list the panel directory (`collect_panel.py`), run `--resume`, and spend the first OPEN candidate. Harness session resume/fork/continue, where present, is a re-entry convenience only — the log, ledger and panel directory are the resumable state, because sessions compact, fork and die, and files do neither.

## 4. Step 0a probe protocol

Before the Traversal Plan, establish what this session can actually do. Probe, per job, by searching the tool list and any deferred-tool/tool-search facility for the primitive's names (delegation, task, sub-agent, workflow, background, todo, plan, schedule, hook, graph, MCP); a deferred-tool search that answers "no matching tools" is the absence signal — record that search and its empty result. Probe once per session; cache the verdicts in the Traversal Plan's tooling inventory; do not re-probe every round.

Tiers are descriptions of the probe result, not permissions:

- **T0 — prose only.** No callable tools beyond conversation. Walk sequentially in the log; panel written per reference in full before reading others (Step 2c fallback); certificate manual. S2/S3 declared as they stand.
- **T1 — tools.** File/shell/graph tools and parallel calls in one block. Frontier computed by script; independent reads, renders and measurements issued together, never serialised by habit.
- **T2 — delegation.** Sub-agents/tasks plus background jobs and a todo/task list. Panel by sub-agent with verdict-as-file; independent spikes in parallel; frontier mirrored into the task list.
- **T3 — orchestration.** A workflow engine, lifecycle hooks, scheduled wakes or durable work-queues on top of T2. Fan-out encoded as a scripted pipeline where the harness's opt-in rules allow (see §7); hooks, where the project already configures them, may checkpoint the frontier — a skill recommends hooks, never assumes or silently installs them; the in-band Step 4 gate enforces the same check everywhere.

Operate at the highest tier the probe actually found. Record the tier and, per Step 0 job, the primitive used or the empty search that proved it absent. "None available" without a named search is not an inventory (Anti-skip rules).

## 5. Job mapping: strongest native primitive first

| Job | Strongest native form | Degradation ladder |
|---|---|---|
| Independent reads, renders, measurements | Parallel calls in one block; none waits for a sibling it does not need | Sequential calls, results still batched into one evidence file |
| Feeler spikes for independent candidates | One sub-agent per spike, launched together, each filing its spike (files/render) before returning | Sequential spikes in the same pass structure |
| Panel seats | One sub-agent per literary reference, **at most three in flight**, slot refilled as each verdict files, prompt ≤ ~350 words pointing at the evidence file, verdict-as-file, three attempts then NOT REPORTED | Written reports per reference, each completed before the next is read |
| Branch comparison | Parallel spikes rendered side by side; Pugh matrix in the log; losers SCRAP-marked, records kept | Sequential branches, same matrix |
| Long renders, builds, crawls | Background job + wait in the launching turn (one long wait call; notification as join point) or owned hand-off recorded in the log | Chunked foreground calls with progress logged |
| Frontier state | Native todo/task list or work-queue mirroring the log table, updated at move start | The log table alone — always maintained, never replaced by the mirror |
| Graph computation | Graph/knowledge-graph query tool if present | `frontier.py` (keep the full graph out of context; recompute, do not re-read); certificate at closure |
| Branch isolation for parallel mutation | Harness worktree/isolation **only** where the project or person allows it; default here is the shared checkout's `main` with spikes as separate files/directories, collisions repaired at merge | Sequential mutation |
| Surviving compaction/session death | File state (log, ledger, panel dir) + `--resume`; session resume/fork as re-entry | Same — files are the protocol at every tier |
| Recurring continuation | Scheduled wake/cron/loop **only** on the person's request for recurrence | Checkpoint + resume point; the run says incomplete |

Two bounds override nominal harness capacity, because both are empirical, not theoretical: at most three panel seats in flight (larger batches lost verdicts to transport failure; the file-first protocol is what makes the bound cheap), and depth-1 fan-out — the frontier lives in the parent/log, sub-agents are leaf workers who never own frontier state, whatever the harness permits nesting.

## 6. Pipeline discipline

Priority order (How the traversal works) governs judgement order at merge, not preparation order. Prepare independent candidates concurrently; land each Decision Record, move and panel judgement one at a time, in priority order. Pipeline, not barrier: one candidate reaching its panel while another is still rendering beats waiting for all renders. A barrier is correct only where a stage needs every result at once — branch comparison, dedup of frontier candidates across the full recomputation, the certificate itself.

## 7. Per-harness primitive names (probe targets, not promises)

Names differ; the jobs do not. A run searches for its own harness's name for each job and records what it found; this index exists so the search starts from evidence instead of a blank page. Anything marked probe-first varies by version, surface (CLI/IDE/cloud) and seat — never instruct a run to assume it.

- **Claude Code.** Parallel tool-call blocks; `Agent` sub-agents (read-only fan-out types for reading, catch-all only for mutation; fork only when the child needs the whole context — never for independent judging); scripted `Workflow` only under its user opt-in; background Bash jobs and `Monitor` (one-shot readiness via background until-loop; silence never reads as success); deferred-tool search (`select:<name>`) as the probe itself; statusline of records in `DESIGN-LOG.md`; plan mode or a read-only planning agent before mutation where present (probe-first); lifecycle hooks in settings are project configuration a skill may recommend, not assume; `/loop`/scheduled wakes only when the person asked for recurrence. Todo/task-tracking tools: probe-first, names vary.
- **gm (MCP harness).** One `run_code` body per step with `Promise.all` inside it; `job_start`/`job_status` waits inside a single call (never polling, never sleeping); child sessions (`next_context({child:true})`) as leaf workers under the parent's frontier; durable rows (`prd_*`/`unknown_*`) as a work-queue that survives hand-off, with `finish` refused while rows are open — the native form of "do not finish early"; fan-out shapes (pipeline default, barrier only at genuine joins, adversarial refutation) in `skill://gm/WORKFLOWS.md`. gm inefficiency seen during a run (oversized uncapped output, a slow path, a wrong result) is reported to the person in the reply so the gm worker can fix it at the source.
- **OpenAI Codex.** Sub-agents spawn on request or by standing instruction (AGENTS.md/skill wording is the trigger; built-in worker/explorer roles); `/plan` for the seeding phase; `codex resume`/`fork` and `--worktree` as re-entry/isolation where allowed; skills under `.agents/skills`; scheduled automations in the app surface only — CLI/IDE probe-first. Concurrency caps are configuration, not constants: read them, do not hard-code.
- **Cursor.** Background/cloud agents and multi-agent parallel runs; sub-agent definitions in `.cursor/agents` (also reads other harnesses' agent dirs); plan mode with background handoff. Feature names here churn between releases: probe the picker/settings, fall back to the parent walking with the ledger.
- **GitHub Copilot.** Custom agent profiles (`.github/agents`, personal `~/.copilot/agents`) as standing roles per graph job; sub-agent delegation where the surface exposes it (probe; not every Copilot surface does); cloud coding agent sessions as long-running delegated walks returning PRs. Where delegation is absent, the session agent walks with the ledger.
- **Google Gemini CLI.** `@`-invoked or auto-selected sub-agents from `.gemini/agents` — depth 1 only, sub-agents cannot call sub-agents, which is this protocol's fan-out shape exactly; plan mode (`--approval-mode=plan`, `/plan`); lifecycle hooks including a pre-compaction flush where configured; shadow-git checkpointing is off by default (settings-gated, probe-first); no native scheduler — headless invocation under external cron is the recurring path, on request only.
- **OpenCode.** Primary agents (`build`/`plan`) and sub-agents (`general`/`explore`) via `@`-mention or the delegation tool (probe both names; version-dependent); background shell runs; custom commands as one-name walk launchers; todo tools probe-first. Prefer the explicit delegation tool call over `@`, which may be absorbed by the primary.
- **Plain chat / unknown harness.** T0. The walk, the panel-by-writing and the manual certificate are the whole protocol; say so, and declare S2/S3 honestly.

## 8. State discipline

- The log's Frontier table and Anchor Ledger are the system of record at every tier. Todo/task mirrors, harness checkpoints, session transcripts and workflow journals are re-entry aids and caches; when mirror and log disagree, the log wins and the mirror is rewritten from it.
- Update frontier state at move start (Step 2e), not at panel time: the checkpoint that matters is the one a crash cannot outrun.
- Evidence travels as files (evidence file, panel directory, spike renders), because return values are the first thing transport failure, compaction and session death destroy. Name the file in every delegation prompt as the report's destination, as its last action.
- Recompute, do not re-read: `frontier.py` and the certificate keep the 334-node graph out of context; a run that re-reads the whole graph into context each round spends its walk's capacity on cartography.

## The certificate derives visited anchors from the log, and a log without them reports zero

`walk_certificate.py` takes the visited anchors from the Anchor Ledger (a section whose heading contains "anchor ledger", one row per anchor with its node id in backticks and a non-empty last cell) or from `Anchors:` lines in Decision Records. A log with neither has no visited anchors, so no neighbour is owed and the certificate reports a failure about the empty walk, not about the candidates.

Witness (2026-12-11): the R0 log had neither, and the certificate printed "WALK NOT CLOSED: 0 visited anchors of 334" with seven OPEN rows. After an Anchor Ledger of eight visited nodes and one DEFERRED row for each of their 39 one-hop neighbours, the same certificate printed "WALK CLOSED: 8 visited anchors of 334; frontier open 0, deferred 39, taken 9" and exited 0. Write the ledger before the frontier, and let the certificate list the neighbours it still owes.
