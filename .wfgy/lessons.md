# WFGY lessons

- 2026-12-11 (walk_certificate.py): a checker built only against the neat spec format failed the real log three ways — superseded Frontier sections read as live, the final Frontier table is 2-column (Item/State), and TAKEN move refs sit in the candidate cell, not the status cell. Fix: test every log parser against the repo's own current DESIGN-LOG.md plus a synthetic closed/open fixture pair before wiring it into SKILL.md; the real log refusing closure under the new rule is the point, not a bug.
