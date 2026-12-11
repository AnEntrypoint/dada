# Critic: Usability (Krug), round max-R20c (Polish, 375 and 1280 folds)

Anchor used: Krug, Don't Make Me Think: the five-second test and the trunk test. Measured at 375 x 812 with reduced motion (tools/measure.py --fold 812 --widths 375) and read from runs/dada-gh-pages-max/r20c-375.png.

Observed:
- Five-second test, what: hero-top "A GRAPHIC DESIGN SKILL FOR AI AGENTS" (13px, top 61) and H1 "Critics who push back." (113 to 195) are in the fold. Answered.
- What next: text action "See what your agent gets" (351 to 395) and header pill "Install" (278 to 353, 8 to 52).
- Phone order, measured: detail 411 to 457, summary 471 to 568 (three on-site links), picture 574 to 728 (231 px wide), caption 728 to 805, inside the 812 fold.
- Mark trace: wordmark DADA*, H1 "push back", eyebrow (index.html:41) "MAKE. QUESTION. GO FURTHER.", detail (index.html:46) "makes, critics break it, remakes", picture alt "MAKE, BREAK, REMAKE".
- Legibility: in the 375 picture crop (x 60 to 320, y 570 to 735) the K of BREAK sits under the tape strip, so the word reads "BREA" plus tape.
- Masthead caption "Directed Ambition Design Agent" is display:none at 900px and below (style.css:30; 0 x 0 at 375).

Findings:
F1 [defect] The first screen names two triads. The eyebrow's "QUESTION. GO FURTHER." (index.html:41) does not match the MAKE, BREAK, REMAKE of the detail, picture and alt text, so the trace breaks after MAKE.
F2 [defect] At 231 px the middle word of the only named mark is partly unreadable: the K of BREAK is under the tape. The one legible BREAK above the fold is the detail's "critics break it".
F3 [claim] On phones the wordmark's asterisk has no gloss above the fold. Hero-top still answers what it is, so this is minor.
F4 [claim] Two first actions compete (Install pill, red CTA). The CTA is the one the copy leads to, so the hierarchy holds.
F5 [premise] Round 2 statuses hold: "checks" links on-site to what/index.html:44 (id="finish", with the walk certificate); the three steps are named in the detail line. No repeat.

Verdict: OBJECT (F1, F2).

Requested change:
- F1: set the eyebrow to "MAKE. BREAK. REMAKE." (index.html:41), or drop it so the detail line carries the triad.
- F2: move the tape or crop the art so the K clears the strip at 231 px, then re-measure the picture box (top 574, bottom 728 must hold).
- F3, F4: none.
- Phone order (detail, summary, picture): PASS on the measured bottoms.
