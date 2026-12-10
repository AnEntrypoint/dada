# DESIGN-LOG: ATLAS site (DADA, Adaptive, Full, lean)

## 1. Traversal Plan
Mode: Adaptive (developer audience). Run type: Full (new site). Pages: Home, Workbench (/app/), Download, Docs, four pages under shared nav. No design pack used (none fits a chart-like tool site).
Frontier:
- DONE: R0 (empty repo); M1 palette; M2 landing plate; M3 workbench views; M4 download/docs; M5 deploy files.
- DONE: first-screen measurement 1280x800 (plate bottom 737) and 375x812 (792).
- OPEN: S4 push (a node breaking the tile gutter); seated panel (not run); S3 two quiet rounds (not run); Krug/Debord dotted pair not run.

## 2. Decision Records
- D1 Palette. Source: IHO night/day charts + IALA buoyage. Night ground #06121e, day #f4ecd8. Hues night: component #34c6e8, module #3ccf7c, function #f1c232, endpoint #ff6b57, database #d9a066, external #a78bfa, package #b4c0cc, signal #ff3ec9. Day: #0a82a6 #14724a #8c7000 #b8321f #7a3e1a #6240c8 #34363c #a8157f. Measured min dE76 31.9 night, 32.2 day. Reason: the topic (charting an unknown coast) names the system. Meaning is also carried by shape (nodes) and line style (evidence).
- D2 Landing graphic: one chart plate summarizing 8 topics from the real analysis of full-stack-fastapi-template (MIT, 856b271). Wide 1200x500 viewBox and a 360-wide phone layout with a full-width map tile (summary form, full chart in workbench). Advanced pole: a data chart as the hero. Acceptable pole: H1 and two buttons beside it.
- D3 Evidence by line style. Advanced: no hue for certainty. Acceptable: legend ladder on home page.
- D4 Local host over a hosted server: safer default (loopback, token, confined reads) and honors "never execute uploaded repositories".
- D5 Committed `site/`, no host build, per the Shadw rule.

## 3. Panel Reports
None run. No seated critic panel reviewed the screenshots in this session. Self-review only, via measurements and the e2e suite; fixes from that are listed in the Compliance Check. A panel (Krug, Debord, Cairo, Holmes/Mace) is still owed.

## 4. Anchor Ledger
Used: nautical chart palette (IHO/IALA), Tufte-style data-ink for the plate, evidence ladder. Not otherwise sourced from the DADA anchor graph; not entered in the DADA ledger.

## 5. Compliance Check
- Run type/mode stated: yes.
- Multi-page: yes (4 pages).
- Shadw/Vercel files: yes; `npm run check` passes (vercel.json x2, fluid.json, root index.html, anchored .vercelignore, absolute og:image).
- First screen complete at both sizes: yes (737<800, 792<812), no sideways scroll, no console errors.
- Legibility probe: self-checked only (trace of recover_password). Not seat-verified.
- Palette ΔE >= 30: yes. Day contrast 3:1 for marks; 4.5:1 not met for some small text uses.
- Mobile floor: partially measured; check_floor.py unavailable.
- Stop conditions: NOT met (no panel, no S3, no S4). Run is incomplete; resume at the Frontier OPEN items.
