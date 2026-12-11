Critic: Evidence (Cairo), R21b

Anchor used: Cairo, How Charts Lie: a figure is honest only if the reader can reproduce it; a witness must show what it is cited for.

Observed: I re-ran tools/measure.py (reduced motion). 375x812: image 231, caption 778, +34. 375/390/1280/1440 scrollWidth equals width. Tablet tops at 700/800/900 (420/484/560/609, 430/494/569/618, 444/508/584/633; picture bottom 1066/1136/1211) match. Range page: 1106.6 and 1244.9 CSS px, currentSrc 1536.webp at 1280 and 1440, naturalWidth 1100. 52 crit_*.md files; SKILL.md Compliance Check has 20 items. what/ edits and index.html "52 seats" and nbsp hold. Round-1 F1, F3, F4, F5 resolved. r21-800.png now shows the summary row, but its picture tile (y 618 to 800) is empty. r21-1280.png shows an empty art tile too. Reproduced: reduced-motion shot at 1280 blank in 2 of 3 runs, art drawn in the third; a no-flag run with --delay 6000 drew it.

Findings:
F1 [defect] r21-800.png and r21-1280.png are cited as witnesses of the picture (evidence change 1, table row 1280: image 680) but show no art; the --shot capture races image decode, so the instrument is non-deterministic.

Verdict: OBJECT

Requested change: F1 recapture 800 and 1280 with the art painted (retry until img.complete and decode() resolve, or add that wait to --shot), reopen both files, and cite only those.
