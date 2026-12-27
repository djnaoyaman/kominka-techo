
import json,re,urllib.parse as url,collections,html,xml.etree.ElementTree as et
from pathlib import Path
from html.parser import HTMLParser
root=Path('dist')
docs={}
class Scanner(HTMLParser):
 def __init__(self):
  super().__init__();self.links=[];self.ids=set();self.h1='';self.inh=False;self.numh=0;self.parts=[];self.headers=[];self.ins=False
 def handle_starttag(self,tag,attrs):
  tagd=dict(attrs)
  if 'id' in tagd:assert tagd['id'] not in self.ids,(name,tagd['id']);self.ids.add(tagd['id'])
  if tag=='h1':self.inh=True;self.numh+=1
  if tag=='section' and tagd.get('id','').startswith("part"):self.parts.append(tagd['id'])
  for k in ['src','href']:
   if k in tagd:self.links.append(tagd[k])
 def handle_endtag(self,t):
  if t=='h1':self.inh=False
 def handle_data(self,s):
  if self.inh:self.h1+=s
for p in root.rglob('index.html'):
 name='/'+str(p.relative_to(root)).replace('index.html','')
 d=Scanner();s=p.read_text();assert not re.search(r'[\x00-\x08\x0b-\x1f\ufffd]',s),name;d.feed(s)
 assert d.numh==1,name
 assert d.h1, name
 data=json.loads(re.search('<script type="application/ld\\+json">(.+?)</script>',s,re.S)[1]);assert data['url'].endswith(name)
 docs[name]=d
assert len(docs)==81,len(docs)
external=set();links=0
for name,d in docs.items():
 for link in d.links:
  u=url.urlparse(link)
  if u.netloc:
   assert u.scheme=='https' and '.' in u.netloc and ' ' not in link
   if 'chatgpt.site' not in u.netloc:external.add(link.split('#')[0])
   continue
  links+=1;dest=u.path or name
  assert dest in docs or (root/dest.lstrip('/')).is_file(),(name,link)
  if u.fragment and not (dest=='/desk/' and u.fragment in ['cost','math','look']):assert u.fragment in docs[dest].ids,(name,link)
for asset in re.findall(r'url\((.*?)\)',(root/'style.css').read_text()):
 assert (root/asset.strip('/')).is_file(),asset
articles={}
for p in Path('data').glob('*.json'):
 if 'rounds' in p.name:continue
 for a in json.loads(p.read_text()):
  k=a['id'];d=docs['/read/'+k+'/']
  assert d.h1==a['title'],(k,d.h1,a['title'])
  assert len(d.parts)==3 and len(a['tips'])==3 and a['stop'] and a['refs'],k
  assert all(r[2] in d.links for r in a['refs'])
  assert k not in articles;articles[k]=a
index=json.loads((root/'index.json').read_text())
assert len(index)==len(articles)==66 and {row['id'] for row in index}==set(articles)
assert len(external)==176,len(external)
assert len(et.parse(root/'sitemap.xml').getroot())==80
for i in range(10):
 voices=[s for p in Path('data').glob('*-rounds.json') for s in json.loads(p.read_text())[i]['voices']]
 assert len(voices)==20 and all(voices)
assert len(set(a['area'].split('・')[0] for a in articles.values() if a['cat']=='world'))==19
print('PASS:',len(docs),'HTML pages,',links,'internal URLs,',len(external),'unique references, all assets, 66 source-matched titles, 198 sections, 198 check items, 19 international country pages, 20x10 reviews.')

