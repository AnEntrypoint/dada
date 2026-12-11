import subprocess, re, glob
for f in sorted(glob.glob("runs/dada-gh-pages-max3/r6-print-*.pdf")):
    txt = subprocess.run(["pdftotext","-bbox","-f","1","-l","1",f,"-"], capture_output=True, text=True).stdout
    ys = [float(y) for y in re.findall(r"yMax=\"([0-9.]+)\"", txt)]
    words = re.findall(r"<word xMin=\"([0-9.]+)\" yMin=\"([0-9.]+)\" xMax=\"([0-9.]+)\" yMax=\"([0-9.]+)\">([^<]+)</word>", txt)
    content = [(float(w[3]), w[4]) for w in words if float(w[3]) < 740]
    content.sort()
    print(f, "maxY", max(ys) if ys else None, "lastContentBelow740", content[-3:] if content else None)
