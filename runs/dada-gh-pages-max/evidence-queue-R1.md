# Evidence, queue round R1 (hero copy and queue items 2, 3, 5, 8)

Run: Polish round on the landing (hero copy change, then one WHOLE round). Mode Adaptive. Cost lean: four seats, one haiku agent each, verdicts filed to panel/queue-R1/. Round cap: one WHOLE round, then one more only if objections remain.

## Change applied (hero detail, owner item O6, queue item 1)

- Before, index.html line 44: "It makes, critics break it, and remakes until its checks hold, or says so." (the claim repeats index.html line 42: "...revises until its checks hold, or says plainly they do not.")
- After: "Read how it decides when it is finished." The link to what/#finish is kept on "finished" (what/index.html line 44 is the #finish paragraph: the run keeps going until its stop conditions hold, or reports the run incomplete).
- The H1 "Critics who push back." and the description are unchanged. The verb "break" leaves the hero text; it stays in the BREAK picture only.
- Other copies of the phrase: none (grep web/ returns only the line above before the edit).
- Stylesheet unchanged, so no version bump.

Candidates weighed (verdicts on disk):
- A, keep as shipped: Krug full-R2 F1 OBJECT ("says one claim twice: index.html:42 and :44; cut one"); Debord tablet-R25 F3 and Krug tablet-R25 F3 deferred the repeat as "no worse", not accepted; Debord R21c F3 "restating the paragraph". Rejected: two seats object to the repeat.
- B, delete the detail paragraph and move the link into the description: Krug tablet-R23 F3 asked for "delete .hero-detail". Rejected for now: Cairo's R21 evidence measured deletion as moving the 375 px void from +34 to +96 and removing the only inbound link to what/#finish. C keeps the link and removes the repeat.
- C, one-line pointer (applied): removes the repeated claim (Krug full-R2 F1 asks for one cut), keeps the link, shortens the detail. Not yet seated: this round judges it.

Measured, before to after (measure.py, reduced motion, index.html, px as [left, top, right, bottom]; detail height and summary bottom in px):

| width | detail height | summary bottom | art bottom | CTA box after | notes |
|---|---|---|---|---|---|
| 375 | 47 to 23 | 546 to 522 | 782 to 759 | 23,324,353,372 | summary links 44 px |
| 390 | 46 to 23 | 522 to 499 | 765 to 742 | 23,301,367,349 | summary links 44 px |
| 651 | 75 to 50 | 765 (unchanged) | 640 (unchanged) | 29,351,243,419 | summary in right column |
| 900 | 49 to 24 | 732 (unchanged) | 607 (unchanged) | 41,387,296,435 | summary links 44 px |
| 1001 | 50 to 25 | 598 to 585 | 633 (unchanged) | 45,413,301,461 | h1 top 182 to 194 (vertical centring) |
| 1280 | 49 to 25 | 649 to 637 | 732 (unchanged) | 58,491,313,539 | summary links 24 px |

Document width equals the viewport at every width (no sideways scroll). H1 lines: 2 at 375, 390, 1001, 1099, 1100, 1280; 3 at 651, 800, 900, 1000.

## Queue items (decided from the verdicts on disk, measured here)

Q2, band headline stacks to three lines, 651 to 1000 px. Measured: h1 is 3 lines at 651, 800, 900 and 1000; 2 at 1001. Verdicts: Krug tablet-R24 PASS and tablet-R25 PASS; Mace tablet-R25 PASS; Cairo tablet-R24 raised no size finding. Krug tablet-R23 F4 was about what the headline says, not its size, and is answered by the eyebrow and by R24/R25 PASS. No seat objects to the size in the latest two rounds. Decision: keep the size.

Q3, empty block under the caption, lower right (about 200 to 230 px at 900 px, Cairo tablet-R22 F4 and F5). Verdicts: Krug tablet-R23 F5 called it dead space (premise, not a defect); Debord tablet-R22 F4 "silence, not spectacle, no objection"; Cairo tablet-R22 F4 "composition is outside my competence". Not raised in tablet-R24 or tablet-R25, when the same picture size stood. The 230 px figure was not re-derived in this round; the figure at 900 px is unchanged by this round (art 354,210,860,607; summary top 633). Decision: keep. The picture size is the S4 push (M33) and the empty block is its consequence.

Q5, desktop summary links 24 px tall at 1001 px and up. Measured: summary link boxes are 24 px tall at 1001, 1099, 1100 and 1280, with a 16 px gap between rows (style.css line 96). WCAG 2.5.8 AA minimum is 24 CSS px. Mace full-R2 F4 asked for this measurement; Mace tablet-R25 measured it (min-height 24, 16 px gap, 2.5.8 met). Decision: keep 24 px; the objection is answered by measurement (no change).

Q8, masthead caption hidden from 1001 to 1099 px. Measured: caption display none at 375, 390, 651, 900, 800, 1000, 1001 and 1099; block at 1100 and 1280. Mace tablet-R22 F1 measured the caption colliding with a nav link at 1000 px and asked for it to be hidden or moved through 1000 px. The hide is the fix that was applied. No seat has objected to it since tablet-R22. Decision: keep hidden through 1099; it returns at 1100.

## Not changed in this round

- The what/ page H1 holds two headlines (Krug polish-R21c F2). Not in the hero and not raised in tablet-R23 to tablet-R25 or full-R2. Left as is; it re-enters if a later round raises it.
- The tape over the K of BREAK (owner item D1). Left as it is.

## Screenshots (all taken by tools/measure.py --shot after the last edit to web/index.html; mtime check: index.html 1796999044, after shots 1796999058 to 1796999066)

- Before: runs/dada-gh-pages-max/queue-before-390.png, queue-before-651.png, queue-before-900.png, queue-before-1280.png
- After: runs/dada-gh-pages-max/queue-after-390.png, queue-after-651.png, queue-after-900.png, queue-after-1280.png

## Caveats

- Reduced motion is on for every capture (RM env). The dark scheme is not captured; the dark hover is computed-only, as in the Full run.
- Cairo's R21 figure "+34 to +96" for the 375 void was measured for deletion (option B), not for option C. This round did not re-derive it; the table above is the measured effect of C.
