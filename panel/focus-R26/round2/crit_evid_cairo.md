Anchor used: Cairo, How Charts Lie: every printed figure traces to its source.
Observed: style.css:402-404 are the three added rules; index.html:40-46 holds the selectors.

F1 [defect] PASS: .hero .hero-cta:focus-visible{opacity:1!important} (style.css:402) reaches the only .hero-cta (index.html:43); author !important opacity outranks the beat-settled animation (style.css:107). Evidence: keyboard witnesses, 651 and 375 px, opacity 1 with animation running.
F2 [claim] PASS: the focus-within rules (style.css:404) match index.html:46 and :44; parent beat40 windows at style.css:106 and :157. Evidence: "Parents at focus", 651 px.
F3 [claim] PASS: .hero .hero-type>.hero-summary (style.css:403) matches because .hero-type is the parent (index.html:40, :46). Evidence: inert-attempt note.
F4 [claim] OBJECT: "The margin brings the 44 px link boxes inside the 800 px fold" overstates. The -6 px margin is 6 of the 16 px first-link shift (760 to 744); the 62 px drop of "How they connect" comes from column-2 placement. Without the margin the boxes sit at 750 to 794, still inside 800. Requested change: credit placement, not the margin.
F5 [claim] PASS: "picture box identical" traces to live f5c790c picture bottoms 436, 497, 538, 579 at 651, 800, 900, 1000, equal to the final table rows.

Verdict: PASS on the CSS and focus mechanism; OBJECT on F4 wording only.
