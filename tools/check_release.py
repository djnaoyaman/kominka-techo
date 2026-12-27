"""Run python check_release.py PATH [--live] to validate the public artifacts for this edition."""
from pathlib import Path
import argparse, collections, hashlib, json, os, re, struct, xml.etree.ElementTree as ET, tempfile, subprocess
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from urllib.parse import urlsplit
ap=argparse.ArgumentParser()
ap.add_argument("root",type=Path)
ap.add_argument("--live",action='store_true')
args=ap.parse_args()
D=args.root.resolve()
rows=json.loads((D/'edition.json').read_text())
base=next(r['url'] for r in rows if r['url'].endswith('/cases/'))[:-6]
paths={r['url'] for r in rows if r['policy']=='index'}
assert len(paths)==80 and len(rows)==81 and sum('/read/' in u for u in paths)==66
assert sorted(paths)==sorted(x.text for x in ET.parse(D/'sitemap.xml').findall('.//{*}loc'))
assert (D/'robots.txt').read_text().strip().endswith(base+'sitemap.xml')
for k in ('url','title','description','image','alt'):
 assert len({v[k] for v in rows})==len(rows),k
seen=set();files=[]
def tag(s,k):
 found=re.findall(r'<meta (?:name|property)="'+re.escape(k)+'" content="([^"]*)"',s)
 assert len(found)==1,k
 return unescape(found[0])
def validate(s,row):
 url=row['url']
 assert url.startswith(base)
 assert re.findall('<link rel="canonical" href="([^"]+)"',s)==[url]
 assert tag(s,'og:url')==url
 assert unescape(re.search(r'<title>(.*?)</title>',s)[1])==row['title']
 assert s.count('<h1')==1 and tag(s,'description')==row['description']
 assert tag(s,'robots').startswith(row['policy'].replace('utility','noindex')+',')
 for service in ('og','twitter'):
  for k in ('title','description','image','image:alt'):
   assert tag(s,service+':'+k)==row[k.replace('image:alt','alt')],(url,k)
 assert tag(s,'twitter:card')=='summary_large_image'
 assert tag(s,'og:image:width')=='1200' and tag(s,'og:image:height')=='630'
 ld=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',s)[1])
 assert ld['url']==url and ld['image']['url']==row['image']
 assert 'Content-Security-Policy' in s and tag(s,'referrer')=='no-referrer'
 assert '実例の写真は各記事の出典からご覧ください。' not in s and '挿絵とイメージ写真は生成AIで制作しています。' not in s
 assert all('noreferrer' in a and 'noopener' in a for a in re.findall(r'<a [^>]*target="_blank"[^>]*>',s))
 assert 'id="top"' in s and 'href="#top"' in s and 'id="addhome"' in s
 if '/read/' in url:assert 'data-canonical="native"' in s and 'data-canonical="copy"' in s
for row in rows:
 file=row['url'].removeprefix(base)+'index.html'
 img=row['image'].removeprefix(base)
 validate((D/file).read_text(),row)
 b=(D/img).read_bytes();seen.add(hashlib.sha256(b).digest())
 assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1200,630)
 files.extend([(row['url'],file,'text/html'),(row['image'],img,'image/png')])
assert len(seen)==81
assert tag((D/'404.html').read_text(),'robots').startswith('noindex')
for f in ['manifest.webmanifest','sitemap.xml','robots.txt','llms.txt','llms-full.txt','edition.json','app.js','extras.js','style.css','favicon.ico','favicon.png','mask-icon.svg','mark.svg','icon-192.png','icon-512.png','icon-maskable-512.png','logo/touch.png','404.html','bold.woff','serif.woff','editorial.ttf']+['img/'+p.name for p in (D/'img').glob('*.webp')]+['logo/'+p.name for p in (D/'logo').glob('*.svg')]:
 assert (D/f).is_file()
 files.append((base+f,f,''))
if (D/'mina-measure.js').is_file():files.append((base+'mina-measure.js','mina-measure.js',''))
print('81 pages, 80 indexable, 81 different 1200x630 PNG cards, 0 duplicate titles/descriptions/OG URLs. Local PASS.',flush=True)
if args.live:
 def check(item):
  url,f,mime=item
  with tempfile.NamedTemporaryFile() as tmp:
   p=subprocess.run(['curl','-sS',*(['-L','--max-redirs','1','--proto-redir','=https'] if f=='404.html' else []),'--retry','1','--connect-timeout','8','--max-time','28','--compressed','--proto','=https','-w','%{http_code} %{content_type}','-o',tmp.name,url],capture_output=True,text=True)
   meta=p.stdout.strip()
   b=Path(tmp.name).read_bytes()
   if f=='!404':return (f,meta,meta.startswith('404') and b'noindex' in b and '表紙へ'.encode() in b)
   valid=meta.startswith('200 '+mime) and b==(D/f).read_bytes()
   if f=='404.html':return (f,meta,meta.startswith('200 text/html') and b'noindex' in b and '表紙へ'.encode() in b)
   if mime=='text/html' and meta.startswith('200 '+mime) and not valid:
    try:validate(b.decode(),next(row for row in rows if row['url']==url));valid=True
    except Exception: pass
   return(f,meta,valid)
 files.append((base+'no-such-page-20261228/','!404',''))
 with ThreadPoolExecutor(6) as pool:
  result=list(pool.map(check,files))
  for i,(_,_,passed) in enumerate(result):
   if not passed:result[i]=check(files[i])
 print(json.dumps({'total':len(result),'passed':sum(ok for f,m,ok in result),'pages':sum(ok and f.endswith('index.html') for f,m,ok in result),'cards':sum(ok and f.startswith('og/') for f,m,ok in result),'failed':[[f,m] for f,m,ok in result if not ok]},ensure_ascii=False))
 if not all(ok for f,m,ok in result):raise SystemExit(1)

