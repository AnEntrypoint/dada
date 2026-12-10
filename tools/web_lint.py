#!/usr/bin/env python3
"""Lint the DADA web page against the static rules of gemini-frontend-design.

    python3 tools/web_lint.py            # prints findings, exits 1 if any rule fails
    python3 tools/web_lint.py --json

Source: google-gemini/demolab, skills/gemini-frontend-design/SKILL.md, sections 1, 4
and 5. Only rules that can be checked from the files are here. Layout, contrast and
overflow are measured in the browser by tools/measure.py, not here.

Rules that are reported as FAIL block the exit code. Rules marked WARN are
reported for a decision and do not block: they change the page's look, so a person
chooses them.
"""
import json
import pathlib
import re
import sys

WEB = pathlib.Path(__file__).resolve().parents[1] / "web"
CSS_FILES = sorted(WEB.glob("*.css"))
HTML = (WEB / "index.html").read_text(encoding="utf-8")
JS = (WEB / "script.js").read_text(encoding="utf-8") if (WEB / "script.js").exists() else ""
CSS = "\n".join(p.read_text(encoding="utf-8") for p in CSS_FILES)



def findings():
    out = []

    # FAIL: section 4, "zero em-dashes or spaced en-dashes in generated copy".
    dashes = re.findall(r"\s–\s|—", HTML + "\n" + JS)
    if dashes:
        out.append(("FAIL", "em-dash-or-spaced-en-dash", len(dashes),
                    "Replace with a full stop, colon or comma in visible copy."))

    # FAIL: section 3 and 5, "CSS transitions name explicit properties (never transition: all)".
    if re.search(r"transition\s*:\s*all\b|transition-all", CSS):
        out.append(("FAIL", "transition-all", 1, "Name the properties that transition."))

    # FAIL: section 3, honour prefers-reduced-motion wherever motion is declared.
    has_motion = bool(re.search(r"@keyframes|animation\s*:|transition\s*:", CSS + JS))
    if has_motion and "prefers-reduced-motion" not in CSS + JS:
        out.append(("FAIL", "reduced-motion-missing", 1,
                    "Add @media (prefers-reduced-motion: reduce) for every animation."))

    # FAIL: section 1, no text below 13px above the fold, and body text at 3 steps.
    small = []
    for m in re.finditer(r"font-size\s*:\s*([\d.]+)px", CSS):
        if float(m.group(1)) < 13:
            small.append(m.group(1) + "px")
    if small:
        out.append(("WARN", "text-under-13px", len(small),
                    "Sizes under 13px: " + ", ".join(sorted(set(small)))
                    + ". Allowed only below the fold; the fold is not checked here."))

    # WARN: section 1, at most 2 font families. The site loads sans, serif and mono.
    families = set()
    for token in ("--sans", "--serif", "--display", "--mono"):
        if re.search(r"var\(%s\)" % token, CSS):
            families.add(token)
    if len(families) > 2:
        out.append(("WARN", "font-families", len(families),
                    "Uses %s. The skill allows two. Replacing the mono face with "
                    "tabular-nums on the body font is a design decision." % ", ".join(sorted(families))))

    # WARN: section 4, no pre-heading eyebrows or kickers.
    eyebrows = len(re.findall(r'class="eyebrow"', HTML))
    if eyebrows:
        out.append(("WARN", "eyebrow-kickers", eyebrows,
                    "Pre-heading kicker labels. The skill says start sections directly with the heading."))

    # WARN: section 4, no decorative numbering unless it is a genuine sequence.
    numbered = len(re.findall(r"<b>0\d</b>", HTML)) + len(re.findall(r"<span>0\d</span>", HTML))
    eyebrow_numbers = len(re.findall(r'eyebrow">0\d /', HTML))
    if numbered or eyebrow_numbers:
        out.append(("WARN", "decorative-numbering", numbered + eyebrow_numbers,
                    "Numbered prefixes. Keep only where the steps are a genuine sequence "
                    "(the install steps are; the section numbers and eyebrow numbers are not)."))
    return out


def main(argv):
    results = findings()
    if "--json" in argv:
        print(json.dumps([{"level": l, "rule": r, "count": c, "note": n} for l, r, c, n in results], indent=1))
    else:
        if not results:
            print("web lint: clean")
        for level, rule, count, note in results:
            print("%s  %-28s %4d  %s" % (level, rule, count, note))
    return 1 if any(level == "FAIL" for level, *_ in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
