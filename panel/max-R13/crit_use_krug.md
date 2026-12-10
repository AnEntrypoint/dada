# Critic: Usability (Krug) — max-R13

**Anchor used:** *Don't Make Me Think* (Steve Krug) — five-second test: what is this, what next? Clickables obvious at rest, not colour/hover-only; few words before action.

**Observed:** Reproduced reduced-motion via `tools/measure.py` at 1280×800 / 375×812: eyebrow+h1 identify a design skill for AI agents; 25-word lede; sole filled CTA `rgb(184,50,32)`, bottom 598/410; pill transparent/bordered; caption bottom 728/779, one visible link per width; node-id underlined at rest; Mobile Floor PASS 12/12. Audit: 60 visible links both widths.

**Findings:**
- F1 [claim] Item 2 overclaims: “What it requires of each ↗” (.artifact-note a: only text-decoration-color) and footer “Source ↗” measure text-decoration:none, no border/fill — colour/arrow only.
- F2 [defect] Desktop caption “SEE THE OBJECTION ↗” never names Panel R1/Arnheim as phone label does; both open panel/R1/crit_formal_arnheim.md.
- F3 [premise] Prompt facts hold: screenshots exist; M17–M21 and max-R12 resolutions in log; R11 hero defects discharged above.

**Verdict:** OBJECT — hero passes, two clickables still disguised.

**Requested change:**
- F1: Underline both at rest (offset 3px); keep ↗; re-measure at 1280/375.
- F2: Add “PANEL R1” to desktop label.
- F3: none.
