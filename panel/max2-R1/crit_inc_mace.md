Anchor used: The Principles of Universal Design (Ronald Mace et al.) — equitable use, perceptible information, tolerance for error, size/space.
Observed: My measure.py probes at 375px (fold 812): .hero-summary a 98x24/121x24/98x24, rows y481/y505 (0px gap); .build-chip display:none at 375/650px, flex at 651/1280px; nav targets 44px high, gaps 8px (30px at 1280px); computed 12px texts home/range 6, install 13, what 64; range 5 specimens, 0 focusable inside, .ui-link 80x17, .ui-word 70x22; install copy buttons 100x44 revealed, one noscript (command only); focus 3px solid rgb(184,50,32).
Findings:
F1 [defect] Size/space: summary links 24px high, rows touch (0px gap); min-height:24px overrides the 44px rule; mobile preset exempts them as inline.
F2 [defect] Spacing: nav gaps 8px at 375px, below 24px; R0 F1 unfixed — presets check size only.
F3 [defect] Perceptible information: 12px text remains (what/ 64 spec spans, install command code, nav/footer), below 13px label rule; 'all overridden' refused (none <12px).
F4 [defect] Equitable use: chip display:none <=650px deletes 'OPEN SOURCE EDITION' for phone/AT; footer says only 'Open source.'
F5 [defect] Intuitive use: specimen .ui-link/.ui-word (17/22px) look tappable, are inert spans, tap does nothing.
F6 [defect] Tolerance for error: no-JS guidance covers only the command; long $dada brief has none, copy buttons stay hidden without JS (clipboard-failure select+status OK).
Verdict: OBJECT
Requested change: F1 min-height:44px, row-gap>=8px. F2 phone nav gap >=24px. F3 all computed text >=13px. F4 sr-only 'Open source edition' <=650px. F5 aria-hidden decorative ui-bar. F6 noscript brief instruction.
