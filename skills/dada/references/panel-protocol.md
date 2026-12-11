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
