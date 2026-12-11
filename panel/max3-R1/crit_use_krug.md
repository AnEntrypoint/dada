Critic: Usability (Krug) — max3 R1 (WHOLE, after M36–M42)

Anchor used: Steve Krug, *Don't Make Me Think* — the five-second test ("What is this, and what do I do next?"), the trunk test on inner pages, one obvious action, and omit needless words.

Observed: All eight R1 screenshots (home/what/range/install at 1280 and 375) and `evidence-r1.md`. Desktop home passes the name-and-claim half of the five-second test at a glance; the action half does not. The conductor's prompt states the hero CTA was demoted and Install is the sole pill — neither the artifact nor the screenshots bear that out, so I judge the rendered page, not the prompt.

Findings:

F1 [defect] Two pill-shaped first actions still compete on home at both widths: the outlined "Install the skill →" nav pill top-right and the filled black "See what your agent gets →" hero pill below the description (1280 and 375 screenshots; source `.hero-cta{background:var(--ink);border-radius:50px}`). My R0 objection is not resolved in the render. Requested change: make the hero action a plain underlined text-action like the range/install ones, arrow included, leaving Install as the only filled pill — or vice versa, but one pill only.

F2 [claim] The "unified text-action" is unified everywhere except home: range and install use underlined text with the arrow pushed to the far end of a rule, while home's hero action is a filled pill whose underlined label sits inside it. A first-timer cannot learn one convention for "the next step." Requested change: one treatment for secondary actions on all four pages, per F1.

F3 [defect] Phone header at 375px (all four pages): "What you get" and "Where it applies" each wrap to three lines and the Install pill wraps to two, crowding the DADA wordmark so the trunk choices must be decoded letter by letter. Requested change: at phone width, shorten nav labels (e.g. "What" / "Range" / "Install") or drop the masthead caption so each item sits on one line; the wordmark must win the row.

F4 [defect] What page delays its payoff with insider words: a ~90-word paragraph (Lite-mode parenthetical included) and then the "ONE OBJECTION, MEASURED — CRITIC: EVIDENCE (CAIRO), R0 … (M38)" block sit before the five outputs, and the text says the real run record "is linked above" while the link sits in the jump-links row below the paragraph. First-timers have to decode panel history before they can act. Requested change: move the objection block below the outputs (or delete it from the first screen) and fix "linked above" to match where the link actually is.

F5 [defect] Legibility probe, range at 375px: the trace-one-mark test fails on the first screen — headline and two paragraphs, then the qualifier "Specimens, not run records — each figure performs its kind in this page's own material," with the identity specimens below the fold. Desktop passes (specimens wholly above fold per evidence, and the three DADA marks read at a glance). Requested change: bring the identity specimens above the fold at phone width, or cut the qualifier sentence that precedes them.

F6 [defect] Home's first screen carries three extra exits in the sculpture caption ("ILLUSTRATION, NOT A RUN RECORD · PANEL R1 OBJECTION ↗ · THIS SITE'S RUN RECORD ↗") plus the "five stop conditions" inline link and summary links — six further clickables competing with F1's two pills before a first-timer has acted once. Requested change: keep the honesty qualifier as plain text (not a link) on the first screen; move the panel-objection link below the fold.

F7 [claim] What genuinely improved and now passes: the install dead pill is gone (plain current-page span), current pages read correctly on what/range/install (trunk test passes at 1280), arrow conventions are finally consistent (→ internal page, ↗ external, ↓ in-page anchor on install), and the desktop five-second test names the site, the enemy ("a prompt pack that stops at a first draft"), and the MAKE/BREAK/REMAKE mark legibly at both widths. No change requested beyond F1–F6.

Requested change: per F1–F6 above; the blocking item is F1 (with F2) — one pill-shaped action on home, hero demoted to the same text-action used elsewhere.

VERDICT: OBJECT
Andon: yes
