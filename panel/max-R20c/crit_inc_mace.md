# Critic: Inclusion (Mace), max-R20c (Polish, whole round 3)

Anchor used: The Principles of Universal Design (Mace et al.), principles 4 (perceptible information), 5 (tolerance for error) and 7 (size and space), checked as WCAG 2.2 criteria.

Observed: /config/dada/web measured in headless Chromium over DevTools, widths 360 to 1280, with real Input.dispatchKeyEvent Tab presses and emulated prefers-reduced-motion, prefers-color-scheme and forced-colors.

Findings:
- F1 [claim] Reading order: DOM, Tab order and visual order agree at 360, 375, 390 and 430 (0 inversions). The phone CSS order (style.css:397, detail 3, summary 4, art 5) restates DOM order (index.html:46, 48, 50), so no reorder is needed on phones. The 651 to 1000 band is DEFERRED and not repeated.
- F2 [claim] Names: the "52 critics" link (index.html:48) has aria-label "52 critics: each arguing from its own books". Its visible words are a prefix, so WCAG 2.5.3 holds. Rendered names at 375 equal the visible text ("What", "Range", "Install →").
- F3 [claim] Focus: 13 real Tab stops at 375 and at 1280, each :focus-visible, with a 3px solid rgb(184,50,32) outline at 5px offset (style.css:2). Ring contrast is 5.2:1 on paper in light and 6.39:1 (#ff6a4d) in dark. Every stop is inside the viewport; the sticky masthead (61 px at 375, 94 px at 1280) sits under scroll-padding-top 104 px.
- F4 [claim] Targets: 0 under 24 px (targets preset, 360, 375, 1280). Phone summary links are 44 px with an 8 px row gap. The inline "checks" link (49 x 20, index.html:46) falls under the inline exception (Mobile Floor M3); its status stands.
- F5 [premise] Refutes the evidence's dark-scheme limit. Emulated prefers-color-scheme: dark (matchMedia true) gives a minimum of 6.07:1 across 44 text-colour/background pairs at 375 and 55 at 1280, 0 failing, including hero text over the dark gradient (style.css:181).
- F6 [claim] Refutes F7's "not measurable" in part. Emulated forced-colors: active keeps the 1 px borders on .pill and the figcaption span, underlines the summary and detail links, and draws a solid 3 px focus outline. The OS Highlight mapping is not verified.
- F7 [claim] Reduced motion holds: the media query and the flag are both true, and all 13 stops are visible after 1.2 s.
- Limit: no screen-reader run. The arrow glyph in the phone caption link name is read aloud (index.html:51); no change requested.

Verdict: PASS
Requested change: none
