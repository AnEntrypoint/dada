# Panel protocol: how a round is convened so no verdict is lost

A panel round is several independent agents run at once, and the harness that
runs them is not reliable. A seat can be launched, do all its work, write its
verdict — and have the connection drop before the verdict reaches the caller.
When that happens the caller sees "failed" and the work is gone.

This is not rare. In one Adaptive run using this skill, seven seats were
launched in a single batch: five of them died with a gateway error and had to
be re-run, and the two that landed first time were the two with the shortest
prompts. The failure is in the transport, not in the doctrine. The protocol
below assumes it will happen again and makes the verdict survive it.

## The rule

**A verdict is a file, not a return value.** A seat has reported when its file
exists. Nothing else counts — not the launch call, not a completion notice, not
anything the caller remembers seeing.

## What the caller does

1. **Make a panel directory before launching anything.** One per round is
   clearest: `panel/R1/`, `panel/R2/`. It is the round's state, so a session
   that restarts can be resumed by listing it instead of re-running everything.

2. **Launch at most three seats at a time.** Launching seven, or even four,
   produced five transport failures in the run above; batches of three with
   short prompts did not fail. A panel of seven is three batches, and the wall
   clock is barely worse because the batches are short.

3. **Keep the seat prompt under about 350 words.** The seats that survived
   repeated failures were the ones whose prompts had been trimmed to the
   evidence pointer, the seat, and the four required output fields. Give the
   seat a file of measured facts to read rather than paraphrasing the artifact
   into the prompt.

4. **Every seat prompt ends with the filing instruction**, naming the absolute
   path:

   > Write your report to `<panel_dir>/<seat>.md` as your last action, then
   > return the same text. If the connection drops, the file is the verdict.

5. **Before re-running a failed seat, check whether its file exists.** A dropped
   agent has usually already written it. Re-running a seat whose verdict is on
   disk wastes the seat and risks two conflicting verdicts under one name.

6. **Bound the retries: three attempts per seat.** After that, stop.

7. **Collect, then write the Panel Report.** List the directory and read what
   is there. A required seat with no file is recorded as
   `NOT REPORTED (3 attempts, transport failure)` — never as PASS, never
   reconstructed from what the caller thinks that authority would have said.
   A required seat that never reports leaves the run incomplete, and the final
   reply says so and names the seat.

## What the seat prompt needs

- Which round and which seat, and the doctrine it argues from alone.
- Where the artifact is, and where the measured evidence file is.
- The four required fields: Anchor used / Observed / Verdict / Requested change.
- The word budget.
- The instruction not to read or react to any other seat.
- The filing instruction, with the path.

Nothing else. Everything else belongs in a file the seat reads.

## Verdict lines for the ledger

`import_log.py` also reads prose verdict lines under a panel heading, so a log whose Panel Reports
summarise verdicts in prose still records seat-rounds — provided each round carries one line in
exactly this shape:

    Verdicts panel/R13/: Arnheim PASS; Debord PASS; Cairo OBJECT; Krug OBJECT.

Names may be comma-, `and`- or slash-joined per verdict (`Arnheim, Cairo, Debord OBJECT`).
Parentheticals after a verdict are ignored by the parser. Prefer the full Step 2c table; the
prose line is the floor, not the ceiling.

## Round numbering across resumed runs

Rounds keep one increasing sequence per artifact (`panel/R0`, `panel/R1`, …). A resumed or
follow-up run on the same artifact may prefix its rounds (`panel/max-R12`, …) provided the log's
Traversal Plan states the prefix and the sequence does not collide with existing directories.
Verification re-seats after an evidence-only correction continue the sequence; they are not new
design rounds.

## Collector

`scripts/collect_panel.py` lists which seats reported and which did not:

```bash
python scripts/collect_panel.py panel/R1 debord shklovsky holmes mace krug sharp bringhurst
```

It prints `REPORTED` or `MISSING` per seat with a word count, refuses to treat
an empty or near-empty file as a verdict, and exits non-zero if any seat is
missing so a retry loop can drive off it.

## Why the file wins

The five failures above each cost a full seat: re-running meant reading the
artifact again from the start, and one seat needed three attempts. Had the
seats filed their verdicts, four of the five would have needed no re-run at
all — the file would have been there when the caller looked.

## Agent launches are asynchronous

`tools.Agent` returns at once with `status: async_launched`. That return is not a verdict. A seat is filed when its report exists in the panel directory, so launch one seat, wait until its file appears (poll about every 15 s, for up to nine minutes), read the file, and only then launch the next seat. A seat whose file has not appeared after the wait is retried, three attempts in all, and then recorded `NOT REPORTED`.

Witness (max-R18, 2026-12-11): the first Arnheim launch returned `async_launched` with its file absent. Waiting for the file returned after 84 s with the verdict in place. Launching the next seat before that wait would have broken the one-seat-at-a-time rule.

## Each seat prompt carries the status of earlier findings

A seat sees only the prompt it is given, so a finding a seat already raised, and that the panel has since declined or deferred, comes back as new. The conductor lists every earlier finding for the artifact with its status in each seat prompt: ADAPTED (with the measurement that shows it), DECLINED-WITH-MEASUREMENT (with the figure), DEFERRED (with its trigger, and whether the trigger has fired). A seat repeats a finding only with the measurement that refutes its decline. A DEFERRED item whose trigger has fired is listed as due.

Witness (max-R19c, 2026-12-11, live 7fb286d): Debord wrote "deferred in b, not measured-and-declined" for the 900 band, which round b had declined by arithmetic; Arnheim wrote "the deferral's trigger has fired" for the stacked hero rules, which round a had deferred to the next edit to the hero rules. Neither seat had the earlier status in its prompt. The double-loop analysis is in runs/dada-gh-pages-max and the DESIGN-LOG for run R20.

## A quote on a page is verbatim from the verdict it cites

A block that quotes a critic must quote the file it links, word for word. "The range poster was a 720px image stretched to about 1,100px" and "Shklovsky calls the fix eleven pixels" were on the live `what/` page, and neither line is in the two verdict files the block links (panel/R1/crit_evid_cairo.md and panel/max2-R1/crit_prov_shklovsky.md). A paraphrase is labelled as a paraphrase, or it is cut.

Witness: Debord, round 3, F1. The block now quotes only the R1 line it can cite ("decoration") and states the range measurement with its round (1107 CSS px at 1280 and 1245 at 1440, on range/).

## A seat is relaunched only after its verdict is copied

A second run of the same seat writes to the same file and overwrites the first verdict. The Krug seat ran twice in round 2 (one run had a broken prompt, the other the corrected one). Both verdicts were kept as crit_use_krug.run1.md and crit_use_krug.run2.md before the second run finished. They agreed on three of five findings and differed on the nav nouns, the caption size and the summary size; each finding was then judged on its own measurement.

Check the seat id before launch: a prompt built from a tuple in the wrong order names the report with the focus text, and the write fails with ENAMETOOLONG.

## A finding that needs a frozen element is an owner decision, not a fix

Under Polish, the layout system and the artwork are frozen. Two round 3 findings needed one of them changed: Mace's tablet order (style.css:324, the picture displays before the detail between 651 and 1000 px, but the DOM order is the reverse, so the focus order differs from the visual order), and Krug's eyebrow triad and the tape covering the K of BREAK at 231 px.

The run logs each one as DEFERRED, out of run type, with the cost it measured and the owner who decides, and offers it as a Full-run move. Changing it would break the freeze the run type states, and a Polish run cannot make that call.

Witness: runs/dada-gh-pages-max/evidence-r20c.md (status list) and the DESIGN-LOG Frontier rows for the tablet band, the eyebrow and the artwork.

## The status list stops repeats across rounds

Each seat prompt carries every earlier finding with its status and its measurement. A seat then repeats a finding only with a measurement that refutes its status.

Witness: round 3 (max-R20c). Krug wrote "Round 2 statuses hold … No repeat"; Mace wrote "The 651 to 1000 band is DEFERRED and not repeated"; Debord's F3 restated the 1px box as refuted, not as a new objection. The 900 band, raised in every round before R20, was not raised.

## A deferred finding comes back as DEFER until the state makes it worse

A finding the owner has been asked to decide is recorded as DEFER with its reason and its resume trigger. A seat that raised it once tends to raise it again as OBJECT in each later round. The round restates it as DEFER, names the owner decision, and is judged on the rest. The finding returns as OBJECT only if the state makes it worse.

Witness: the hero detail sentence. Krug, round 1 F2, round 2 F2 and round 3 F1; Debord, round 2 F2 and F4 and round 3 F3. Each restated it as DEFER under owner item O6 with the reason, and none objected again while the sentence was unchanged.

## A seat's premise about a rule is checked against the rule's line before a finding stands

Mace's round-1 finding read the hero's focus ring as absent in forced colours, because the forced-colours rule it found covered only the showcase and install sections. The rule at style.css:321 gives every a:focus-visible a Highlight ring in forced colours. Round 2 OVERRULED the finding on that line and on a forced-colours emulation, and round 3 confirmed it.

Witness: panel/polish-R21b/crit_inc_mace.md (its F2 premise), panel/polish-R21c/crit_inc_mace.md (its F3), and the R21b resolutions table in evidence-r21b.md.

## A batch of background launches is not a three-seat bound until each in-flight seat is counted

Background agent launches return at once with an agent id, so a batch of three followed by a fourth in the same script puts four seats in flight. Round R22 launched three seats in one batch and the fourth in the next step, and all four were running within a second. The bound is kept by counting the in-flight agent ids and waiting for a completion notification before the next launch. Rounds R22b and R22c did this.

Witness: the R22 launch results, four `async_launched` records between 11:44:27 and 11:44:30; the R22b and R22c launch records, one completion awaited before each later launch.

Second witness (R23, 2026-12-11): Cairo, Krug and Debord were launched in one script. Mace was launched only after the Krug and Debord completion notices (12:09:20 and 12:09:24), so Cairo and Mace were the only two seats in flight at its launch.

## A seat is briefed only on captures that exist when it launches

The round R22c evidence named the 900 px capture before it had been taken. The Krug seat, launched first, reported the capture missing, and the file was there ten seconds after its launch. Captures are taken, opened and listed in the evidence before any seat is launched, and each evidence path is checked on disk first.

Witness: panel/tablet-R22c/crit_use_krug.md, finding F4 (the missing capture); runs/dada-gh-pages-max/r22c-900.png, taken after the launch.

Second witness (R23, 2026-12-11): runs/dada-gh-pages-max/r23-651.png, r23-900.png and r23-1000.png were captured at 12:07 and opened before the R23 seats launched at 12:08:53; the R23 evidence lists only those paths.

## A round label with a letter suffix is read by the ledger importer and the seat rater

The importer matched round labels with a pattern that cannot see a letter after the digits, so rounds labelled R22b and R22c were read as no rounds at all, and the seat rater failed on the label "22B" when it sorted rounds by their digits. Both now read a suffixed label as its digits and then its suffix. A full run that uses sub-rounds (R22, R22b, R22c) is recorded only after the importer reports its seat-rounds.

Witness: the R22 log before the fix, `import_log.py` reported "0 seat-rounds over 0 rounds" and `rate_seats.py` raised ValueError on "22B"; after the fix, the same log reports "12 seat-rounds over 3 rounds, 35 outcomes" and the rating prints.


## Process findings, Full run R0 to R2 (2026-12-11)

### A verdict is released only by a file written after its own launch

- Rule: a seat's wait is released only by a verdict file whose modification time is after that seat's launch and whose first line carries the round marker (R2 files start with "R2 <seat>:"). A file that already exists is not a verdict.
- Witness: in R1 a Krug agent launched at 13:51:53 was still running when an earlier launch's file landed at 13:53:41. The wait released on that file, Debord started, and two Krug agents were in flight for one seat. The R2 wait checked the modification time and the marker, and all four R2 verdicts were fresh.

### Brief each seat from the round's own evidence and artifact

- Rule: build each seat prompt from the round's evidence file and name the artifact (the working tree, or the committed bytes, stated). Check that the verdict cites the round's files before counting it.
- Witness: in R1 the wrapper built the prompt from the R0 template. The first Krug verdict judged git HEAD and cited the cta-R0 screenshots (its F7: "I judged committed bytes"). The R1 brief named the working tree as the artifact and listed the R0 files as superseded; that verdict was the one counted.


## Process findings, queue round R1 and R2 (Polish, lean)

- A verdict wait is tested before it gates anything. The wait for a verdict file tested existence through an un-awaited shell promise, so every file read as missing and the fourth seat was never launched; the wait ran to its limit with three verdicts already on disk. Witness: queue R1, the eval timed out with three Agent calls and no fourth. Use `file(path).exists()` (or an awaited test), and check the helper once against a file that exists before the loop relies on it.
- Each verdict cites a line and a property, and each evidence column names the element it measures. Witness: Cairo queue R1 F1 (the 16 px spacing is the column gap of `gap:2px 16px` at style.css line 96, not a row gap); Cairo queue R2 F1 (a table column measured the paragraph, so its figures differed by 1 px from the link box it was meant to report).

## Process findings, queue round R3

- A verdict is the completion signal, and an Agent call is a launch. The call returns a handle (async_launched, with an agentId) before the seat has read anything. A wait or retry loop that reads that return as a failure relaunches the seat. Witness: round three launched eight agents for four seats; no verdict file existed until the completion notices; TaskStop stopped the eight before any file was written. Rule: wait on the verdict file in the panel directory, and before any relaunch list the running tasks for that seat.
- Judge the state as pushed, and check what arrived before the push. A push can be rejected because the remote moved; the state the seats judged is then no longer the state on main. Witness: round three judged 2d92dd5; origin/main moved to bfc24e8 (another session's poster landing) before the push. The fixes were rebased and measured on bfc24e8, and the record says the seats did not judge that state.
- A seat's premise is checked against the cited line before it becomes an ADAPT. Witness: Debord F2 and F3 and Cairo F1 were refuted by reading the lines they cited (what/index.html line 44 and ol#outputs, the hero detail sentence on index.html line 44); Krug F3 was confirmed (15 words), and was OVERRULEd on its reason, not its count.

## Process findings, queue round R3 push (cross gate and forced colours)

- A gate probe that reads a named element's animation fails on a page whose motion was removed on purpose. The cross probe errored with "no animation on .hero-art img" on origin/main, and cross_gate failed at every width. The page was correct: walk.css sets .walk-art img{animation:none}. Rule: a probe that depends on motion samples the state the page actually has, and says so in its output (static:true), so the gate still measures the graphic.
- A fixture that must fail is checked for geometry before a zero total is read as a pass. The first cross fixture moved the description over the poster and reported total 0 with crossed 0 on every word, so the overlap never happened. Rule: a fixture also reports the px the probe crossed (crossed above 0 for the word under test). Witness: the rebuilt fixture crossed 5,248 px and failed at total 1.
- Forced colours are emulated by the probe that reads them. The measure tool's --forced-colors flag applies only to --shot; an expression run under it sees the normal page (matchMedia false). The Tab probe emulates before navigation and records fc on each stop. Witness: fc true at every stop with --forced-colors; the expression check returned false.
