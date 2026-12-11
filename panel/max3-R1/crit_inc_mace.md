# Critic: Inclusion (Mace) (crit_inc_mace) — max3 R1 WHOLE (after M36–M42)

Anchor used: *The Principles of Universal Design* (Ronald Mace et al.) — Principle 2, Flexibility in Use; Principle 4, Perceptible Information (every mode); Principle 5, Tolerance for Error; Principles 6–7, Size and Space.

Named check — focus visibility, run myself: light scheme all pages/widths compute `solid 3px`, showcase `rgb(255,212,156)`, install `rgb(231,206,148)`, footer `rgb(184,50,32)` offset 3px. Dark scheme via `CHROME_ARGS=--force-dark-mode`: footer link computes `3px solid rgb(255,106,77)` offset 3px = 6.72–6.87:1 on `#0a101d–#080d17`; dark contrast preset `n=0` on what/range/install @375.

F1 [defect] Print mode is illegible in the showcase (new, M39). `style.css:469` print sets `.showcase-section,.install-section{background:#fff}` with no colour reset: section text `#f2efe6` = 1.15:1 on white, install steps `#d7d4c9` = 1.48:1 with background graphics off (browser default), and `a{text-decoration:none!important}` strips the link signifier. My headless print-to-PDF of `what/` shows the showcase heading strip pale on white. Requested change: print block resets descendant colours to a dark ink and keeps/provides a link signifier; print the rendered proof (evidence is still source-only).

F2 [defect] Forced-colours focus may lose the cascade. Block present (`style.css:474`, grep 1), but `a:focus-visible` (0,1,1) loses to `.showcase-section :focus-visible` (0,2,0) and `.install-section :focus-visible` (0,2,0) unless the UA forces outline colour. Emulation unavailable here (three Chrome flags tried; `forced-colors:active` stayed false), so this is unverified either way. Requested change: name those two selectors inside the forced block, emulate via CDP `Emulation.setEmulatedMedia`, print the result.

F3 [premise] R0 F1/F2 otherwise answered: forced block borders pill/chips/caption/seat-argue in `CanvasText`; footer dark focus verified above (light-scheme footer 4.58–4.67:1). Residual: range `mark-chip--ink/--paper/--red` all read “DADA*” and now share one `CanvasText` border — the three-way distinction rests on caption order alone in forced colours. Requested change: per-chip ink/paper/red label, or state the caption-order limitation in evidence.

F4 [premise] Targets (2.5.8 duty): `under24=[]` all pages @1280/375 confirmed by my probe; ≤650px legend fix works (what/ legend links 27px @375, range `[]`). Scope still unstated beside `[]`: inline-in-sentence links (home “five stop conditions” 137×20; what/ “What it requires of each” 203×15 @1280) are the inline exception. Sub-44 but ≥24 standalone remain: what/ summary links 31px @375, range masthead 43×51 @360. Requested change: state the exception in evidence.

F5 [premise] Cross @375 `total=1` stands but is a transient beat instant (my run: CTA, 136px, 1.15:1 at u=0.425; evidence names the description word) — end state clean, @1280 `total=0`. Small text/reduced motion pass: `tinyText=[]`, reduced-motion flag verified live. Perf preset failure is the dbus environment, not the page.

VERDICT: OBJECT
Andon pulled: yes — F1 print illegibility (F2 until emulated).
