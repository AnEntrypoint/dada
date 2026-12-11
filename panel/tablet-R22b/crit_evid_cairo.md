Anchor used: Cairo, How Charts Lie: a figure is honest only if the reader can rebuild it from disclosed basis (source, scale, omitted cases).

Observed: r22b-651.png and r22b-900.png match the table (picture 174 to 416 and 511; headline 3 lines; summary 2 lines, separators gone; right column empty under the caption). style.css:30 hides the caption through 1099 px; style.css:44 sets --bleed 40px on the img only. validate: skills/dada/seats holds 52 crit_ files, matching the printed "52 seats".

Findings:
F1 [claim] The derivation "--bleed = 8vw + 158 px = 230 px at 900 px" does not hold in the band: style.css:35 sets --over max(9.3vw,42px) and --cross 122px for widths up to 1000 px, which gives about 206 px at 900. The 230 px and the "cross 3,1,2,1 at stock sink" are therefore unreproducible as stated.
F2 [claim] Round-1 Cairo F2's cause, "later rules", is unnamed. My arithmetic from 0.74fr/1.26fr gives a 358 px picture at 651 and about 558 at 1000; the shipped table implies 363 and 562.
F3 [claim] The reduced-motion measurement table is not a measurement of the 40 px sink; no motion capture is cited for the judged change.
F4 [premise] Caveat 3: the empty block is stated, with a cost in px but no verdict. Fine as disclosed.

Verdict: OBJECT

Requested change:
F1: restate the stock sink from style.css:35 (about 206 px at 900) and re-derive the cross counts, or name the measured value.
F2: name the overriding selector.
F3: cite the unreduced cross-preset row for the sink.