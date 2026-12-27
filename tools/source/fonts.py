from pathlib import Path
import re
from subprocess import run
# Keep all searchable headings and the intro text in Mincho on every platform.
from html import unescape
heads=set('検索部位から探す')
for p in Path('dist').rglob('index.html'):
 doc=p.read_text()
 for t in re.findall(r'<(h[1-4]|summary|b|a)\b[^>]*>(.*?)</\1>',doc,re.S):
  heads.update(unescape(re.sub('<[^>]*>','',t[1])))
 for t in re.findall(r'<p class="lede">(.*?)</p>',doc,re.S):heads.update(unescape(t))
 if p==Path("dist/index.html"):heads.update(unescape(re.sub(r"<[^>]*>","",doc)))
Path('/tmp/kominka-glyphs').write_text(''.join(sorted(heads))+'一二三四五六七八九十第章回零1234567890')
for n,w in [('Regular','serif'),('Bold','bold')]:
 run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSerifCJK-'+n+'.ttc','--font-number=0','--output-file=dist/'+w+'.woff','--text-file=/tmp/kominka-glyphs','--flavor=woff','--layout-features=*'],check=True)
