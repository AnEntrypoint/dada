**Anchor used:** Bringhurst, *The Elements of Typographic Style* — type honours content: few harmonious families, emphasis inside the family, a measure of roughly 45–75 characters, leading and tracking scaled to size, proportional faces for continuous reading.

**Observed:** My tools/measure.py runs (@1280, @390, all four pages): h1 Georgia 73.7/37.6px, tracking −4.79/−2.44px; eyebrow/spec/excerpt ui-monospace 12–15px; body DM Sans 15px/23.25–24.75px. Evidence: floor PASS 12/12 per page, contrast n=0, overflow []. (Screenshot viewing was unavailable here; figures are from the rendered pages.)

**Findings:**
- F1 [defect] Emphasis changes family, weight and colour, inconsistently: home @390 first em Bodoni 37.6px ink, second 30.1px red; elsewhere Bodoni at h1 size. Four families serve the text.
- F2 [defect] Display tracking −0.055em to −0.065em and leading .94–1.0 persist down to 37.6px — tight setting not relaxed as size falls.
- F3 [defect] .run-excerpt (what/, quoted objection prose) is ui-monospace 15px/24px, 648px wide @1280 (72ch max): a mechanical face for continuous reading.
- F4 [claim] Body honours its measure: 46ch, 15px at 1.55–1.65 leading, curly punctuation, clear eyebrow/h1/body hierarchy.

**Verdict:** OBJECT

**Requested change:** F1: one display family; italic same family/size, colour alone varies. F2: ease tracking toward 0 below ~48px; leading ≥1.02 on multi-line display. F3: reset excerpt in DM Sans at 46–55ch. F4: none.
