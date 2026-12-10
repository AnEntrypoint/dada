import re, subprocess, sys
before = subprocess.run(['git','show','HEAD:web/index.html'],capture_output=True,text=True).stdout
# account for punctuation fixes already in working tree: compare against current file pre-format
before = open('web/index.html').read()
BLOCK = ['html','head','body','header','footer','main','section','article','div','figure','figcaption','nav','ul','ol','li','p','h1','h2','h3','h4','pre','table','thead','tbody','tr','td','blockquote','meta','link','title','script']
pat = re.compile(r'(?<!\n)(<\/?(?:' + '|'.join(BLOCK) + r')(?:\s[^>]*)?>)')
out = pat.sub(r'\n\1', before)
out = out.replace('\n\n', '\n')
open('web/index.html','w').write(out)
def text(h):
    h = re.sub(r'<script.*?</script>', '', h, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', t).strip()
print('text identical:', text(before) == text(out))
print('lines before/after:', before.count(chr(10)), out.count(chr(10)))
# tag sequence identical (ignoring whitespace-only differences)
tags = lambda h: re.findall(r'<\/?[a-zA-Z][^>]*>', h)
print('tags identical:', [re.sub(r'\s+',' ',t) for t in tags(before)] == [re.sub(r'\s+',' ',t) for t in tags(out)])
