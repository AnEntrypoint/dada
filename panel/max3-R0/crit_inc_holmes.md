# Critic: Inclusion (Holmes) — R0 premortem

Anchor used: *Mismatch: How Inclusion Shapes Design* (Kat Holmes): exclusion is a mismatch between person and design, not a deficit in the person; fixing it for the mismatched person usually extends to many.

F1 [defect] Jargon before gloss.
Observed: Home names "five stop conditions", "Lite mode", "no move quota" (web/index.html:47), sending newcomers off-page to SKILL.md for the first; the "52 seat definitions" link (line 49) has a screen-reader name invoking unexplained `pick_panel.py`. On what/, "Traversal Plan", "Anchor Ledger", "canon", RULES/BREAK/WELCOME/LENSES precede any plain gloss.
Requested change: Gloss each term visibly at first use (a seat = critic arguing from one book; stop conditions = checks before finishing); drop the filename from the aria-label or gloss it.

F2 [defect] Legend after the code it explains.
Observed: what/ graph rows span 3029–5655px at 375px (evidence R0); cluster labels run through ten blocks before "BAR COLOUR = THE ANCHOR'S CLUSTER..." appears. Words are printed by each title, so not colour-only, but readers still meet code before key.
Requested change: One-line "how to read this" legend above the first row; keep printed cluster words.

F3 [defect] Install assumes the maker's premise.
Observed: install/index.html:51 requires "Node.js for npx, a terminal, and an agent the skills CLI supports"; `skills-lock.json` (line 55) and "fresh agent turn" (line 63) go unexplained, manual route only "copy skills/dada yourself". A chat-fluent designer without a CLI is mismatched out.
Requested change: Plain prerequisites — what each thing is, where to get it — an explicit no-terminal route, and `skills-lock.json` in words. ($dada is glossed; keep that.)

F4 [premise] Mechanical exclusion refused by measurement.
Observed: Evidence R0: contrast n=0, overflow 0, under24=[], imgsNoAlt=0 everywhere. My runs: `measure.py --preset mobile` under44/under24/tiny n=0 at 360/390/430; font probe 0 nodes ≤12.5px at 375/1280, all pages (11–12px CSS source overridden); duplicate captions display:none per width; animation:none under reduced motion.
Requested change: None. Re-run probes on the max3 layer so nuance adds no new mismatch.

VERDICT: OBJECT
Andon pulled: yes
