- Anchor used: Alberto Cairo, *How Charts Lie* — a printed figure is only as honest as its reproducible procedure: source, method, basis and limits stated, so any reader can re-derive it.
- Observed: Reproduced with tools/measure.py on staged copies, CHROME_ARGS=--force-prefers-reduced-motion, nominal-width basis (evidence-r9.md:4-5): 1280x800 exact; 375x812 img/caption/hero bottoms 12px below claim; slots measured at 375/500/650/768/1280; excerpt and R1 links read in web/index.html:23,36 and panel/R1 files.
- Findings:
  F1 [defect] 375 bottoms irreproducible: claimed img 719, caption 775, hero 839 (evidence-r9.md:11-13) vs reproduced 707/763/827 (fold 812, fonts loaded, delay 8000 same); x/w/right and Lite gloss 465 match, so "37px above fold" is actually 49px.
  F2 [claim] 1280x800 reproduced exactly: img x648 w600 bottom 689 right 1247, caption=summary=hero bottom 708, Lite gloss 618, navy eyebrow 732-751 in fold (evidence-r9.md:8-10); 600/1280=46.9% rounds to stated 47%.
  F3 [defect] Slots verified nominally (375: 215/375=57.3vw, 500: 58.0, 650: 380/650=58.5, 768: 685/768=89.2, 1280: 46.9) but sizes 59vw (web/index.html:23) overstates the 421-650 band by up to 5px, and sits on <source> while img.sizes reads "" — neither unstated caveat appears in evidence-r9.md:14-15.
  F4 [defect] Centring margins printed 72/73 (evidence-r9.md:11); raw reproduced 72.28/72.30 both round to 72.
  F5 [claim] Excerpt quote whole and verbatim against panel/R1/crit_formal_arnheim.md F2 (web/index.html:36); Krug illegibility and Cairo 4px-premise links separate there, and all panel/R1 links (index.html:23,36) resolve to tracked files.
- Verdict: OBJECT
- Requested change: F1 re-measure 375 settled and correct bottoms/margin-to-fold, or state the differing procedure that yields +12px; F3 note slot-vs-rendered rounding and source-element basis; F4 correct margins to 72/72; F2/F5 none.
