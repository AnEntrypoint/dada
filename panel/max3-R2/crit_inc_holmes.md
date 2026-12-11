# Critic: Inclusion (Holmes) — max3 R2 (WHOLE, after M43/M44/M46)

Anchor used: *Mismatch: How Inclusion Shapes Design* (Kat Holmes) — exclusion is a mismatch between person and design, not a defect in the person; fixing it for those currently mismatched extends to many. Checked per seat brief: unglossed jargon, screen-reader names, direct-landing newcomers, phone/situational (including print) limits.

Observed: All eight screenshots (`r2-{home,what,range,install}-{1280,375}.png`), `r2-what-print-p1-1.png`, `evidence-r2.md`, and the four pages in `/data/workspace/dada/web/` in source order (visible text, link labels, `aria-label`s), re-checked myself rather than trusting the evidence summary.

Findings:

F1 [claim] R1 F1 is fixed — home seats now glossed visibly. Observable: `r2-home-1280.png`/`r2-home-375.png` summary reads "52 seats arguing from books"; source keeps the fuller screen-reader label ("52 critic seats: critics who argue from their own books"). Sighted and screen-reader newcomers both get the gloss at first use. Requested change: none.

F2 [claim] R1 F2 is fixed on what/. Observable: intro in both what/ shots (and print p1) now reads "five stop conditions hold (five checks before it may finish)" and "Lite mode, the short version only when you ask: one change, one round of critics" — visible appositive, plain words replacing "move". Requested change: none.

F3 [claim] R1 F3 residual is fixed — folder clause landed. Observable: `r2-install-1280.png` and source read "Run the command from the folder holding your project," after the glossed terminal/Node.js/npx prerequisites and the no-terminal route. Requested change: none.

F4 [defect] Print — the core spec rows print illegibly pale. Observable: `r2-what-print-p1-1.png` shows 01 Traversal Plan and 02 Decision Records labels and values ("Approach / judged on its own terms…", "Change / what changed…") in near-white tan/grey on white, effectively unreadable; the `@media print` rules in `style.css` darken body/install text to `#111` but leave the deliverable spec text in its muted screen colours. A low-vision or print reader is excluded from the page's central content — a situational mismatch the screen contrast pass (n=0) does not cover. Requested change: set spec labels/values to a print-safe ink (e.g. `#111`) in the print block and re-render the proof page.

F5 [defect] Range/ direct landing still assumes the premise. Observable: `r2-range-{1280,375}.png` intro — "the same loop applies elsewhere: no fixed number of moves, no preset template, the graph traversed differently each time… A run stops when the whole holds" — leaves "moves", "graph traversed" and "run" unglossed with no link to the graph legend on what/; only the specimen caption far below glosses traversal ("the order the work is taken in"). Same direct-landing logic as R1 F2, now on the page M43 did not touch. Requested change: one clause at first use (e.g. "the graph — the map of which book informs which — traversed…") or link "graph" to `what/#graph`.

F6 [defect] Install §02 — "open frontier" unglossed, stop conditions glossed only by cross-reference. Observable: source and `r2-install-375.png` read "names its open frontier" with no appositive for what a frontier is, and "the five stop conditions, the five checks linked from the home page" sends a direct-landing newcomer off-page to learn what the checks are. Requested change: inline both — "its open frontier (the work not yet reached)" and "(five checks before it may finish)".

F7 [premise] R1 F5 transient scope is now honestly stated. Observable: evidence-r2 scopes cross to the settled state (n=0 at 1280/375; total=1 @1280 only transiently during sink entrance; reduced-motion path reports no animation), and labels the post-shot phone-nav 44px fix as unverified in the R2 pngs (heights unchanged at 44px). Requested change: none — keep that scope wording in any final claim.

VERDICT: OBJECT
Andon: yes — pull until F4 prints legibly; F5/F6 are one clause each and should ride the same fix. The R1 Andon (visible gloss, F1) is lifted: M43 landed it.
