# DADA slides preset

A format for **PowerPoint and PDF presentations** that must be edited by people afterwards and still look designed. Use it when a brief asks for a deck, a pitch, a state-of-the-union, a board or investor update, a training deck or a report that will be presented. It works with the Full, Polish and Extend run types; a deck is not a website, so the website rules (Shadw and Vercel config, Landing run, favicon) do not apply, but the Mobile Floor does when the PDF is read on a phone (text never under 12 pt on a 13.3 in slide, which is the floor of this preset).

Reference build: the Autheo State of the Union deck, 12 slides (`autheo-state-of-the-union/` in the Autheo workspace).

## What the format is

- **One `deck.json` and one `theme.json`.** The deck lists slides; each slide names a layout and gives its text. The theme gives the font, the footer and the palette. Content is data, never positions.
- **One scene, two renderers.** `build_deck.py` turns each slide into a list of rectangles, text boxes and pictures in inches, then draws it twice: as a native `.pptx` (python-pptx: real text boxes, real shapes, real pictures, speaker notes) and as HTML printed to `.pdf` by Chrome or Edge. The two cannot drift, because they share the scene.
- **Layouts** (add more by writing one function that returns a scene): `title` (big title, subtitle, status chips), `table` (header, rows, status badges), `stats` (big numbers and bullets), `shot` (a screenshot with side notes), `shots2` (two screenshots with captions), `cards` (a grid of cards with a colour bar), `steps` (numbered steps and a code line), `closing` (columns with a closing line).
- **Run:** `python build_deck.py deck.json --out out/` (needs `python-pptx`, `Pillow`, Chrome or Edge). Use a fresh `--user-data-dir` if you capture screenshots with headless Chrome, or a stale profile lock hangs it.

## Rules that earn the grade

1. **One idea per slide, and the title says it.** A title is a sentence a listener could repeat ("Four things live, two on the way"), not a topic ("Status").
2. **Ten to twelve slides for a half-hour talk.** Every slide earns its place; move detail to speaker notes.
3. **Real screenshots, real numbers.** Pictures are captures of the live thing, captioned with what they show; every number is computed from the source (a catalog count, a test run, a dashboard), never typed from memory. State what is not working on its own slide, in a table with an owner for each gap.
4. **Palette from the topic, one hue per category** (per the DADA palette rule), plus one reserved signal colour; status never rests on colour alone (the badge always carries a word). Measure contrast: body text 4.5:1, large text 3:1 on the slide background.
5. **Type:** body 14 pt or larger on a 13.33 x 7.5 in slide, titles 32 pt, hero numbers 58 pt; no more than about 40 words in a text block; at most three type sizes per slide.
6. **Render and look.** Convert every slide to an image (PDF pages) and check it at full size: no overflow, no clipped text, nothing under 12 pt, pictures not stretched, nothing outside the slide. A deck that was not looked at is not finished.
7. **Notes carry the talk.** Each slide has speaker notes with the one line to say and the source of its numbers.
8. **Deliver both files**: the `.pptx` to edit and the `.pdf` to send.

## Using it from DADA

State the preset in the Traversal Plan at R0. The Breaker is the slide that must carry the argument (usually the status table or the screenshot slide); the panel brief for each critic is the rendered PDF pages, not the JSON. Seats: Krug (can a stranger follow the title line alone), Cairo (are the numbers true, with sources), Debord (what is claimed and what is shown), plus one for the audience (Sharp for a client, Mace for access).
