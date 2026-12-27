# -*- coding: utf-8 -*-
"""Generate the complete static edition of 古民家再生手帖. Run with python3 build.py"""
from pathlib import Path
import json,html,re,itertools,collections,urllib.parse
E=lambda s:html.escape(str(s),quote=True)
read=lambda name:json.loads(Path(f'data/{name}.json').read_text())
J=lambda obj:json.dumps(obj,ensure_ascii=False,separators=(',',':'))
base='https://kominka-techo.mossyelf3.chatgpt.site'
import os
root=Path(os.environ.get('TECHO_DIST','dist'))
title='古民家再生手帖'
today='2026-12-27'
buckets=['desk','washi','craft','japan','local','world','more']
byfile={f:read(f) for f in buckets if Path(f'data/{f}.json').exists()}
articles={}
for f,arr in byfile.items():
 for a in arr:
  assert a['id'] not in articles
  a['file']=f
  if f=='local':a['cat']='local'
  articles[a['id']]=a
def icon(name,w=22):
 d={'search':'<circle cx="10.5" cy="10.5" r="7.4"/><path d="m16 16 5.2 5.2"/>','save':'<path d="M5.5 3.5q0-.8.8-.8h11.4q.8 0 .8.8V21L12 16.4 5.5 21Z"/>','menu':'<path d="M2 6h20M2 12h20M2 18h20"/>','x':'<path d="M5 5l14 14M5 19 19 5"/>','prev':'<path d="m14.8 5-7 7 7 7"/>','next':'<path d="m9.2 5 7 7-7 7"/>','grid':'<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z"/>','book':'<path d="M2 4c4-1 7.5 0 10 2q4-3 10-2v15q-5.4-1-10 2c-2.8-2-6.8-2.9-10-2zM12 6v15"/>','note':'<path d="M5 2h14v20H5zM2.5 6h5M2.5 12h5M2.5 18h5M11 7h5M11 12h5"/>','print':'<path d="M6 9V3h12v6M6 17H3V9h18v8h-3M6 14h12v7H6zM17 11.5h1"/>','check':'<path d="m4 12 5 5L20 6"/>'}[name]
 return f'<svg class="icon {name}" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
from cover import SECTIONS,front,field_notes
def brand(reverse=False):
 tail='-White' if reverse else ''
 return f'<a class="brand" href="/" aria-label="古民家再生手帖　表紙"><picture><source media="(max-width: 1100px)" srcset="/logo/Kominka-15-Small{tail}.svg"><img width="180" height="72" src="/logo/Kominka-15{tail}.svg" alt="古民家再生手帖"></picture></a>'
logo=brand()
cats={'plan':'再生の基本','diy':'DIY・修繕','local':'日本の再生事例','world':'世界の再生事例','use':'利活用・開業'}
topics={'start':('再生の基本','この家、どこから直そう。門の外で一枚、写真を撮るところから。'), 'diy':('DIY・修繕','引き戸が、あと一寸でつかえる。毎朝のことだと、その一寸が気になる。'),'structure':('構造・素材','土壁の中に、わらが一本。床板の下に、もう一本の木。見えないところに、ちゃんと仕事がある。'),'window':('建具・断熱','窓は閉めた。足首は、まだ寒い。すきま風を探すところから、冬の家を考える。'),'use':('古民家の利活用','店にする。宿にする。月に一度、六人で集まる。鍵を開ける日のことから、費用と手続きを考える。'),'world':('世界の再生事例','豚舎で絵を見て、納屋で曲を録る。古い家の、二度目の仕事。'),'local':('日本の再生事例','北海道の牛舎に、子どもの遊び場。西陣の織屋に、土をこねる人。家のつづきは、土地ごとに違う。'),'all':('記事一覧','障子の一マスから、一軒まるごと人に貸す話まで。')}
def fileids(*fs):return [a['id'] for f in fs for a in byfile.get(f,[])]
def group(c):return [k for k,a in articles.items() if a['cat']==c]
groups={'start':group('plan'),'diy':group('diy'),'structure':'timber-seismic-survey wall-layers floorboard-care clay-trowel plaster-masking kakishibu-sample salvage limewash-swatch bare-wood-brush tatami-grain brass-pulls major-renovation-permit asbestos-before-diy'.split(),'window':'shoji-square shoji-roll window-seal winter-zone fusuma-backing shikii-strip moisture-log sliding-track door-hinge-check cloth-draught-roll curtain-hem brass-pulls'.split(),'use':group('use'),'world':group('world'),'local':group('local')}
groups['all']=list(dict.fromkeys(['first-survey','shoji-square','hizume-hirai','clay-trowel','durslade-farm','winter-zone']+[k for x in itertools.zip_longest(*[(groups['use']+groups['local']) if g=='usemix' else groups[g] for g in ['diy','start','world','usemix']]) for k in x if k]))
assert set(groups['all'])==set(articles)
numbers={k:f'{i:02}' for i,k in enumerate(groups['all'],1)}
counts=collections.Counter(a['cat'] for a in articles.values())
pics={}
def assign(sheet,names):
 for i,n in enumerate(names.split()):
  for k in n.split(','):
   if k!='-':pics[k]=(sheet,i)
assign('spread','- small-building-new-use - first-survey,shiwa-magai')
assign('craft','shoji-roll clay-trowel floorboard-care rainwater-route timber-seismic-survey room-map brass-pulls cloth-draught-roll seasons')
assign('world','durslade-farm xiadi-bookstore music-barn bukchon-center aveleda-wine bolberg-office nishijin-clay yufuin-konjak,minpaku-or-inn cafe-kitchen-plan')
assign('tools','shoji-square shoji-roll fusuma-backing shikii-strip,sliding-track tatami-grain kakishibu-sample limewash-swatch,plaster-masking bare-wood-brush moisture-log door-hinge-check curtain-hem wall-layers')
assign('local','shiwa-winter rain-check open-day two-renovation-estimates fire-safety-for-guests shiwa-reuse-grants hizume-hirai ueno-sakuragi workshop-math old-house-electricity salvage shiwa-autumn')
pics.update({'window-seal':('craft',0),'winter-zone':('craft',7),'ebetsu-dairy':('local',0),'major-renovation-permit':('craft',5),'asbestos-before-diy':('craft',4),'kuki-bookshop':('spread',1),'iya-ochiai':('spread',3),'hirao-circle':('world',8),'sa-taronja':('spread',2),'hobart-barn':('world',5),'itaipava-stable':('world',7),'karoo-lodge':('spread',2),'madhav-bagh':('world',7),'hoian-gallery':('world',0)})
assign('more','legnano-floor strehla-hall ixiim-rope pelissanne-tree marrakech-skate slotfelt-barn payangan-indigo sa-taronja hobart-barn itaipava-stable karoo-lodge madhav-bagh')
assign('extra','window-seal kuki-bookshop iya-ochiai hirao-circle yufuin-konjak fire-safety-for-guests old-house-electricity asbestos-before-diy major-renovation-permit winter-zone hoian-gallery ebetsu-dairy')
pics['sliding-track']=('craft',0)
pics['plaster-masking']=('extra',4)
def art(k):return '/read/'+k+'/'
def lib(g):return '/library/'+g+'/'
def pic(k,cls='phot'):
 sheet,i=pics.get(k,('spread',2))
 cols,rows={'spread':(2,2),'craft':(3,3),'world':(3,3),'more':(4,3),'extra':(4,3),'tools':(4,3),'local':(4,3),'icons':(3,2)}[sheet]
 return f'<span class="{cls} sheet s-{sheet}" style="--cols:{cols};--rows:{rows};--x:{i%cols};--y:{i//cols}" aria-hidden="true"><span></span></span>'
for i,g in enumerate(topics):pics['icon-'+g]=('icons',i)
nav=[('/guide/','はじめての方へ'),(lib('diy'),'DIY・修繕'),('/cases/','再生事例'),(lib('use'),'利活用'),('/desk/','現場手帖'),('/sources/','資料室')]
def navlinks(links):return ''.join(f'<a href="{u}">{n}</a>' for u,n in links)
header=f'''<header><div class="head">
<button class="parts-link" type="button" data-open="parts" aria-haspopup="dialog"><span>部位から探す</span><i aria-hidden="true">＋</i></button>
{logo}
<button type="button" class="find-link" data-open="finder" aria-label="記事を検索" aria-haspopup="dialog">{icon('search',18)}<span>検索</span></button>
</div></header>'''
dock=f'''<nav class="dock" aria-label="主要メニュー">
 <a href="/#features">特集</a><a href="/library/all/">記事一覧</a><a href="/desk/">現場手帖</a>
 <a class="saved-link" href="/saved/" aria-label="保存した記事">{icon('save',15)}保存<i></i></a>
 <button data-open="mobile" type="button" aria-label="目次を開く" aria-haspopup="dialog"><span lang="en">MENU</span>{icon('menu',16)}</button></nav>'''
def dialogtop(label):return f'<div class="dialogtop"><b>{label}</b><button type="button" data-close aria-label="閉じる">{icon("x",25)}</button></div>'
def findbox():return f'<label class="searchfield">{icon("search")}<input type="search" placeholder="障子、雨漏り、古民家カフェ など" aria-label="キーワード" maxlength="100"></label>'
def chrome():
 links=[('/','表紙'),('/#features','巻頭特集'),(lib('all'),'記事一覧')]+nav+[(lib('local'),'日本の再生事例'),(lib('world'),'世界の再生事例'),('/saved/','保存した記事'),('/editors/','編集会議と方針')]
 return f'''<footer><div class="foot-head">{brand(True)}<div>古民家再生とリノベーションの専門誌</div></div><nav>{navlinks(links)}</nav>
 <div class="credit"><span>© 2026 MINA</span></div></footer>
 {dock}
 <dialog id="finder" aria-label="記事を検索">{dialogtop("記事を検索")}{findbox()}<div class="terms">{"".join(f'<button data-word="{x}">{x}</button>' for x in ["紫波","障子","断熱","補助金","土壁","宿","畜舎"])}</div><p class="count" aria-live="polite"></p><div class="hits"></div></dialog>
 <dialog id="mobile" aria-label="目次">{dialogtop("目次")}<nav>{navlinks(links)}</nav></dialog>
 <dialog id="parts" aria-label="部位から探す">{dialogtop("部位から探す")}{explorer(True)}</dialog>
 <div id="toast" role="status" aria-live="polite"></div>'''
def skin(path):
 if path.startswith('/read/'):return 'cat-'+articles[path.split('/')[2]]['cat']
 return next(('cat-'+k for k,(_,slug,_,_) in SECTIONS.items() if path==lib(slug)),'')
sitemap=[]
def page(path,h,body,desc='',kind='',struct=None):
 d=desc or '古民家再生とリノベーションの専門誌。DIYの手順、耐震・断熱の考え方、国内外の再生事例と利活用の方法を、原資料とチェックリスト付きで紹介します。'
 t=h+'｜'+title if h else title+'｜古民家再生とリノベーションの専門誌'
 p=root/path.lstrip('/')
 p.mkdir(parents=True,exist_ok=True)
 data=struct or {'@context':'https://schema.org','@type':'WebSite' if path=='/' else 'CollectionPage','name':h or title,'url':base+path,'inLanguage':'ja'}
 if path not in ['/saved/']:sitemap.append(path)
 (p/'index.html').write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title>
<meta name="description" content="{E(d)}"><meta name="theme-color" content="#ffffff"><link rel="apple-touch-icon" href="/logo/touch.png"><link rel="icon" href="/mark.svg"><link rel="canonical" href="{base+path}">
<meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{base+path}"><meta property="og:locale" content="ja_JP"><meta property="og:type" content="{'article' if kind=='reading' else 'website'}"><meta property="og:image" content="{base}/logo/cover.png">
<link rel="preload" href="/bold.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{J(data)}</script><script src="/app.js" defer></script></head><body class="{kind} {skin(path)}"><a class="skip" href="#content">本文へ</a>{header}<main id="content">{body}</main>{footer}</body></html>''')
def heading(name,url='',action='記事一覧'):
 return f'<div class="section-title"><h2>{name}</h2>'+ (f'<a class="more" href="{url}">{icon("grid",17)}{action}</a>' if url else '')+'</div>'
def save(k,detail=False):return f'<button data-save="{k}" class="bookmark {"textsave" if detail else ""}" aria-label="記事を保存" aria-pressed="false">{icon("save",19)}'+('<span>記事を保存</span>' if detail else '')+'</button>'
def card(k):
 a=articles[k];meta=a['area'] if a['cat'] in ['local','world'] else a['label']
 return f'''<article class="card cat-{a['cat']}" data-id="{k}"><a href="{art(k)}">{pic(k)}<div class="meta"><em>#{numbers[k]}</em><b>{cats[a["cat"]]}</b><span>{E(meta)}</span></div><h3>{E(a["title"])}</h3></a>{save(k)}</article>'''
def grid(ks):return '<div class="grid">'+''.join(card(k) for k in ks)+'</div>'
def roll(ks):
 return '<div class="roll">'+''.join(f'<a href="{art(k)}"><small>{articles[k]["label"]}</small><span>{E(articles[k]["title"])}</span></a>' for k in ks)+'</div>'
def start(h,d,pre=''):
 labels={'記事一覧':'STORIES','古民家再生、はじめの一歩。':'START HERE','構造・素材':'MATERIALS','建具・断熱':'WINDOWS','古民家の利活用':'NEW USES','再生事例':'PLACES','資料室':'SOURCES','編集会議と方針':'EDITORS','現場手帖':'FIELD NOTES','保存した記事':'SAVED',**{v[3]:v[2] for v in SECTIONS.values()}}
 en=labels[h]
 return f'<div class="wrap inside"><div class="crumb"><a href="/">表紙</a><span>/</span>{pre}{h}</div><div class="intro"><div class="poster" lang="en" aria-hidden="true" style="--len:{len(en)}">{en}</div><div><h1>{h}</h1><p>{d}</p></div></div>'
from house import parts,kit

def explorer(modal=False):
 head='' if modal else heading('家の絵から探す')
 anchor='' if modal else 'id="house"'
 pins='';controls='';answers=''
 for i,(n,x,y,h,d,ids) in enumerate(parts):
  b=f'data-part="{i}" aria-pressed="{str(i==0).lower()}"'
  pins+=f'<button {b} aria-label="{n}" style="left:{x}%;top:{y}%">{i+1}</button>'
  controls+=f'<button {b}><span>{i+1}</span>{n}</button>'
  answers+=f'<div data-info="{i}" {"" if i==0 else "hidden"}><h3>{h}</h3><p>{d}</p>{roll(ids)}</div>'
 return f'''<section class="block explorer" {anchor}>{head}<div class="explore-in"><div class="housemap"><div><img width="1536" height="1024" src="/img/house.webp" loading="lazy" alt="瓦屋根と木組み、障子、土壁、床、土間のある民家のイメージ">{pins}</div><small>絵の番号か部位の名前を選んでください。</small></div><div class="discovery"><div class="choices">{controls}</div><div aria-live="polite">{answers}</div></div></div></section>'''


def desklink():return field_notes()
footer=chrome()
page('/','',front(articles,numbers,groups['all'],counts,desklink(),findbox),kind='front')

paths=[('家を見立てる','晴れた日と、雨のあと。同じところから二枚撮る。危険な場所には入らない。',['first-survey','room-map','rainwater-route','moisture-log']),('工事の範囲を決める','石綿、耐震、確認申請の相談を先に。見積書には、残すものも書き込んでもらう。',['asbestos-before-diy','timber-seismic-survey','major-renovation-permit','two-renovation-estimates','shiwa-reuse-grants']),('小さな手入れを試す','障子なら一マス。左官なら見本板を二枚。安全を確かめ、小さく試す。',['shoji-square','tatami-grain','bare-wood-brush','clay-trowel','kakishibu-sample']),('使い方を考える','家に住む。店を開く。人を招く。同じ玄関でも、必要な手続きは違う。',['winter-zone','shiwa-magai','small-building-new-use','open-day','workshop-math']),('手入れを続ける','直した日を、手帖に書く。隣に、次に見に来る人と日付を。',['seasons','shiwa-winter','floorboard-care'])]
def pathblock(i,t,d,ls):return f'<section class="step"><div><small>第{"一二三四五"[i]}章</small><h2>{t}</h2><p>{d}</p></div>{roll(ls)}</section>'
page('/guide/','はじめての古民家再生',start('古民家再生、はじめの一歩。','建具は古い。閉めても風が入る。けれど、開けると二間向こうに庭が見える。<br>直したいのも、残したいのも、同じ一枚だったりする。')+f'<a class="spotlight" href="{art("first-survey")}">{pic("first-survey","cover")}<div><span>最初に読む</span><h2>下見の日は、鉛筆と<br>カメラを持って。</h2><p>鍵をもらうと、つい中へ急ぐ。最初の一枚は、門の外から。</p><span class="btn">下見の手順を読む</span></div></a>'+''.join(pathblock(i,*p) for i,p in enumerate(paths))+explorer()+desklink()+'</div>')
def places():
 return ''.join('<section class="block cat-'+c+'">'+heading(topics[c][0],lib(c),f'{len(groups[c])}件すべて')+'<div class="regions">'+''.join(f'<a href="{art(k)}"><b>{E(articles[k]["area"])}</b><span>{E(articles[k]["title"])}</span></a>' for k in sorted(groups[c],key=lambda k:articles[k]['area']))+'</div></section>' for c in ['local','world'])
page('/cases/','再生事例',start('再生事例','漁村の坂の上に、本屋が一軒。田んぼの真ん中にも、本屋が一軒。ひとつは三重。もうひとつは中国、福建省。')+places()+'</div>')
def catnav(active):return '<nav class="chips">'+''.join(f'<a class="{skin(lib(g))}" href="{lib(g)}" '+('aria-current="page"' if g==active else '')+'>'+topics[g][0]+'</a>' for g in ['all','start','diy','structure','window','use','local','world'])+'</nav>'
for g,ids in groups.items():
 h,d=topics[g]
 page(lib(g),h,start(h,d)+catnav(g)+f'<div class="filterbox">{findbox()}<span class="count" role="status">全{len(ids)}件</span></div>'+grid(ids)+'<p id="nohit" hidden>条件に合う記事がありません。語句を短くするか、記事一覧から探してみてください。</p></div>',kind='archive')
page('/saved/','保存した記事',start('保存した記事','記事のしおりを押すと、このブラウザで読み返せます。')+'<div class="empty" hidden>まだ保存した記事はありません。<br><a class="btn" href="/library/all/">記事を探す</a></div><div class="grid"></div></div>',kind='bookmarks')
def refurl(r):return f'<a href="{E(r[2])}" rel="noreferrer noopener" target="_blank"><b>{E(r[0])}</b><span>{E(r[1])}</span></a>'
def checks(id,items):
 return '<div class="checks">'+''.join(f'<label><input type="checkbox" data-check="{id}-{i}"><span>{E(s)}</span></label>' for i,s in enumerate(items))+'</div>'
def more(k,a):
 related={'first-survey':['room-map','asbestos-before-diy','timber-seismic-survey'],'shiwa-winter':['seasons','winter-zone','shiwa-reuse-grants'],'shoji-square':['shoji-roll','fusuma-backing','shikii-strip'],'shiwa-magai':['hizume-hirai','open-day','durslade-farm'],'hizume-hirai':['cafe-kitchen-plan','shiwa-magai','shiwa-reuse-grants'],'durslade-farm':['ebetsu-dairy','open-day','shiwa-magai'],'clay-trowel':['wall-layers','plaster-masking','limewash-swatch'],'moisture-log':['rainwater-route','window-seal','winter-zone'],'open-day':['workshop-math','small-building-new-use','hizume-hirai'],'workshop-math':['open-day','two-renovation-estimates','shiwa-reuse-grants']}
 if k in related:return related[k]
 linked=[s for s in [['window-seal','winter-zone','curtain-hem','cloth-draught-roll','moisture-log'],['floorboard-care','bare-wood-brush','kakishibu-sample','salvage','brass-pulls'],['timber-seismic-survey','major-renovation-permit','asbestos-before-diy','old-house-electricity'],['fire-safety-for-guests','minpaku-or-inn','small-building-new-use','iya-ochiai'],['clay-trowel','wall-layers','limewash-swatch','plaster-masking'],['shoji-square','shoji-roll','sliding-track','shikii-strip','fusuma-backing']] if k in s]
 ids=linked[0] if linked else group(a['cat'])
 i=ids.index(k)
 return (ids[i+1:]+ids[:i])[:3]
def figure(k):
 figs={
 'shoji-square':('<g fill="#eadac2" stroke="#846447" stroke-width="1"><rect x="22" y="10" width="218" height="145"/><rect x="300" y="10" width="218" height="145"/></g>'+''.join(f'<rect x="{x+11+c*67}" y="{21+r*45}" width="61" height="38" stroke="#8d7359" fill="#faf8ef"/>' for x in [22,300] for c in range(3) for r in range(3))+'<rect x="100" y="66" width="61" height="38" stroke="#ad3b24" fill="#cb5a3922" stroke-width="2" stroke-dasharray="4 3"/><rect x="374" y="62" width="70" height="46" fill="#ce503547" stroke="#ad3b24" stroke-width="2"/>','内側で紙を切る','桟の上まで重ねる','点線は切る位置。補修紙の四辺が、桟に残した紙に重なるように。'),
 'shoji-roll':('<rect x="115" y="10" width="310" height="146" fill="#f9f4e9" stroke="#987458" stroke-width="8"/><path d="M193 10v146M270 10v146M346 10v146M115 59h310M115 109h310" stroke="#987458" stroke-width="5"/><rect x="120" y="11" width="300" height="74" fill="#fff" opacity=".87"/><rect x="112" y="76" width="316" height="18" rx="7" fill="#e8e4d4" stroke="#978e7a"/><path d="M138 0v22M270 0v22M402 0v22" stroke="#b13b24" stroke-width="14"/>','', '', '朱色が仮留めの三点。紙を半分まで広げて、両端と縦枠が平行かを確かめます。'),
 'kakishibu-sample':(''.join(f'<rect x="{40+i*170}" y="10" width="120" height="126" fill="{color}"/><path d="M{75+i*170} 10q-11 40 6 60t-2 66m41-126q9 30 0 60t7 66" stroke="#503312" opacity=".25" fill="none"/><text x="{100+i*170}" y="166" font-size="18" text-anchor="middle">{strg}</text>' for i,(color,strg) in enumerate(zip(['#ecd6ac','#cf9761','#935433'],['無塗装','一回塗り','二回塗り']))),'','','試し塗りの比較例。実際の色は材、塗料、乾燥期間で変わります。'),
 'winter-zone':('''<rect x="30" y="5" width="480" height="161" stroke="#3c423c" fill="#f6f3ec" stroke-width="2"/><path d="M326 5V166H30V5Z" fill="#c446251e" stroke="#ad3b24" stroke-width="3"/><path d="M30 108H326M162 5V108M232 5V108M326 108H510" stroke="#4c4c40" fill="none"/><g font-size="17" text-anchor="middle"><text x="96" y="58">寝室</text><text x="197" y="58">便所</text><text x="279" y="58">脱衣所</text><text x="420" y="58">座敷</text><text x="417" y="143">縁側</text><text x="86" y="143">廊下</text></g><path d="M129 71V133H197V81" stroke="#ad3b24" fill="none" stroke-width="3" stroke-dasharray="6 3"/>''','','','計画を考えるための模式図。点線は夜の移動、朱色の囲みは断熱を相談する範囲の例です。')}
 if k not in figs:return ''
 drawing,x,y,s=figs[k]
 tag=f'<text x="131" y="185" text-anchor="middle" font-size="18">{x}</text><text x="409" y="185" text-anchor="middle" font-size="18">{y}</text>' if x else ''
 return f'<figure><svg viewBox="0 0 540 195" role="img" aria-label="{s}">{drawing}{tag}</svg><figcaption>{s}</figcaption></figure>'
def reading(k,a):
 h=E(a['title']);h=re.sub(r'(一マスだけ、|一枚だけ|六十二平方メートル|はじめの一歩。|はじめての|まちづくり|ギャラリー|200㎡|カーテン|すきま風|シェアキッチン|板の間|張り替える|冬の紫波、|雨どい|耐震診断|住まい|持ち主|工事費|月に一度、|たわみ|隙間|一棟貸し|民泊と旅館業|体験会|損益分岐点|雨漏り)',r'<span class="nobr">\1</span>',h);g={'world':'world','local':'local','plan':'start','use':'use','diy':'diy'}[a['cat']]
 n='日本で考えたいこと' if g=='world' else ('使い方のヒント' if g=='local' else '確認しておくこと')
 rel=more(k,a)
 labels=a['area'] if g in ['world','local'] else cats[a['cat']]
 dest='math' if k in ['open-day','workshop-math'] else 'cost' if k in ['two-renovation-estimates','shiwa-reuse-grants'] else 'look'
 nextpage={'math':'体験会の収支を試算する','cost':'工事費を比較する','look':'下見の記録をつける'}[dest]
 srcinfo=''
 equipment=f'<div class="equipment"><b>用意するもの</b><p>{kit[k]}</p></div>' if k in kit else ''
 blocks=''.join(f'<section id="part{i}"><h2>{E(t)}</h2><p>{E(p)}</p>'+(figure(k) if i==1 else '')+'</section>' for i,(t,p) in enumerate(a['body']))
 body=f'''<div class="wrap inside"><div class="crumb"><a href="/">表紙</a><span>/</span><a href="{lib(g)}">{topics[g][0]}</a><span>/</span>{a['label']}</div>
 <div class="story-top"><div class="meta"><b>{labels}</b><span>{a['label']}</span>{save(k,True)}</div><div class="story-title"><h1>{h}</h1><span lang="en">#{numbers[k]}</span></div></div>
 <div class="article-layout"><article class="story"><div class="byline">古民家再生手帖 編集部　2026.12.27</div>
 <p class="lede">{E(a['intro'])}</p>
 <div class="caution"><b>{'日本での応用にあたって' if g=='world' else '先に確認したいこと'}</b>{E(a['stop'])}</div><details class="mini-index"><summary>この記事の目次</summary>{''.join(f'<a href="#part{i}">{E(t)}</a>' for i,(t,p) in enumerate(a['body']))}<a href="#todo">{n}</a><a href="#refs">出典と参考資料</a></details><div class="kit-mobile">{equipment}{pic(k,"cover")}<small class="caption">イメージ図（AI生成）{srcinfo}</small></div>{blocks}
 <section class="to-do" id="todo"><h2>{n}</h2>{checks(k,a['tips'])}<small>チェックはこのブラウザに保存されます。</small></section>
 <div class="rowlinks"><a class="btn" href="/desk/#{dest}">{icon("note",19)}{nextpage}</a><button class="linebtn" data-print>{icon('print',19)}印刷</button></div>
 <section id="refs" class="refs"><h2>出典と参考資料</h2>{''.join(map(refurl,a['refs']))}</section></article>
 <aside><div class="sticky"><h3>この記事の目次</h3>{''.join(f'<a href="#part{i}">{E(t)}</a>' for i,(t,p) in enumerate(a['body']))}<a href="#todo">{n}</a><a href="#refs">出典と参考資料</a>{equipment}<a class="side-pic" href="#part0" aria-label="本文へ">{pic(k,"cover")}</a><small class="caption">イメージ図（AI生成）{srcinfo}</small><a href="/guide/">はじめての古民家再生</a></div></aside></div>
 <section class="block">{heading("あわせて読む",lib(g),topics[g][0])}{grid(rel)}</section></div>'''
 struct={'@context':'https://schema.org','@type':'Article','headline':a['title'],'description':a['intro'],'datePublished':today,'inLanguage':'ja','author':{'@type':'Organization','name':title+' 編集部'},'url':base+art(k),'articleSection':cats[a['cat']],'citation':[r[2] for r in a['refs']]}
 page(art(k),a['title'],body,a['intro'],'reading',struct)
for k,a in articles.items():reading(k,a)


roles={'desk':['民家史','住宅設計','東北の暮らし','地域編集','実用書'],'craft':['木工','左官','建具','建築環境','生活工芸'],'japan':['建築法規','防災','現場安全','住宅経済','事業運営'],'world':['世界建築','農村文化','産業遺産','ランドスケープ','空間デザイン']}
board={f:read(f+'-rounds') for f in roles}
def meeting(i):
 themes=['最初の観察と、手を入れる前の判断','残したい場所と構造をどう両立するか','今の姿を記録し、改修に備える','材料の性質と設備の条件を知る','暮らしと費用の釣り合いを取る','地元の条件を調べて使い方を決める','材料を引き継ぎ、部屋に新しい役割を探す','人を招く日のための段取り','続けられる規模と運営を考える','季節を越えて安全に使い続ける']
 s=f'<details><summary>第{i+1}回　{themes[i]}</summary>'
 for f,rs in roles.items():
  r=board[f][i];k=r['id'];assert len(r['voices'])==5
  s+='<section><h3>'+E(r['topic'])+'</h3><dl>'+''.join(f'<dt>{role}</dt><dd>{E(v)}</dd>' for role,v in zip(rs,r['voices']))+'</dl><p><b>反映内容　</b>'+E(r['edit'])+'</p><a class="storylink" href="'+art(k)+'">'+E(articles[k]['title'])+'</a></section>'
 return s+'</details>'
page('/editors/','編集会議と方針',start('編集会議と方針','『古民家再生手帖』は、古い家の手入れと使い方を考える、MINAのウェブ専門誌です。')+'''<div class="prose"><h2 id="voice">この手帖の文体</h2><p><strong>言葉は短く。暮らしの手触りは、残す。</strong></p><p>人を見る目はやわらかく、暮らしの矛盾には目ざとく。木の艶。障子を透く光。目に映るものを、端正な言葉で書く。可笑しみは、ときどき自分に返ってくる。余韻は読み手に預ける。手順と数字、危険なところは、最後まで書く。</p><h2>調べ方と記事の見方</h2><p>国内外の公的資料、保存修復団体の手引き、メーカーの施工説明、専門誌、施設の公式発表を、AIを使って調査・編集しました。取材は公開資料による文献調査です。現地訪問、関係者への聞き取り、実施工による性能試験、有資格者による監修は行っていません。</p><p>出典は記事末にまとめています。事例の日本での応用、チェックリスト、試算は本誌の提案です。写真調の画像やテーマの挿絵は生成AIによるイメージで、紹介した建物の実景を示すものではありません。実物はリンク先の写真や図面でお確かめください。</p>
<h2>作業に入る前に</h2><p>耐震性、石綿の有無、工事の適法性、補助制度の適用は、建物と地域で変わります。2026年12月27日を編集基準日とし、法令・募集状況・公開時間などは最新の公的案内を優先します。現場では専門家の確認と製品の取扱説明書に従ってください。</p>
<h2>20人の仮想編集長による10回の会議</h2><p>専門の異なる20人の編集長をAIで設定し、5人ずつ四つの分科会に分けて、資料の確認、企画、原稿の見直しを10回繰り返しました。下記は各回の論点と反映した内容をまとめたものです。発言は仮想のもので、実在する編集者や出典元の見解を表すものではありません。</p></div>
<div class="meetings">'''+''.join(meeting(i) for i in range(10))+'''</div><div class="prose"><h2>保存とプライバシー</h2><p>しおり、確認欄、現場手帖の入力内容にはブラウザのローカルストレージを使います。別のブラウザや端末には同期されず、閲覧データを消すと失われます。個人情報や鍵の情報は入力しないでください。外部資料へ移動した先では各サイトの方針が適用されます。</p></div></div>''')
sources={}
for k,a in articles.items():
 for r in a['refs']:
  sources.setdefault(r[2].split('#')[0],(r,[]))[1].append(k)
def source(s):
 r,ks=s
 return '<div class="source-item">'+refurl(r)+'<span>'+''.join(f'<a href="{art(k)}">{E(articles[k]["title"])}</a>' for k in ks)+'</span></div>'
page('/sources/','資料室',start('資料室',f'全{len(articles)}記事のもとになった、{len(sources)}件の資料。媒体名やテーマで検索できます。資料名を押すと別のタブに出典が、記事名を押すと本誌の本文が開きます。')+f'<div class="filterbox">{findbox()}<span class="count" role="status">全{len(sources)}件</span></div><div class="source-list">'+''.join(map(source,sorted(sources.values(),key=lambda p:p[0][0].casefold())))+'</div><p class="empty" hidden>該当する資料はありません。検索語を変えてください。</p></div>',kind='sources')
def entry(k,label,v='',unit='円'):
 return f'<label>{label}<span><input type="number" inputmode="numeric" id="{k}" min="0" max="{999999999 if unit=="円" else 999}" step="1" value="{v}" placeholder="未入力" data-field>{unit}</span></label>'
def row(s,k):return f'<div><span>{s}</span><strong id="{k}">未入力</strong></div>'
cost=['現地調査・設計・手続き','仮設・撤去・処分','基礎・耐震・構造','屋根・外壁・雨どい','断熱・窓・建具','給排水・電気・空調','内装・左官・仕上げ','諸経費・その他']
inspections=['所有者の許可と修繕履歴を確認した','安全な位置から全景と屋根の線を撮った','雨どいと地面に水が流れた跡を記録した','残したい場所と未確認の範囲を書いた','建築士に耐震と石綿調査の相談をした','次に訪ねる日と管理する人を決めた']
def notes(key,s):return f'<label>{s}<textarea rows="3" id="{key}" data-field maxlength="5000"></textarea></label>'
look='''<section class="deskpanel" data-panel="look"><h2>下見の記録</h2><p>建物の安全を診断するものではありません。危険を感じたらその場を離れ、立ち入りの可否を専門家に確認してください。</p><div class="twofields"><label>記録日<input type="date" id="visit" data-field></label><label>次の訪問予定日<input type="date" id="next" data-field></label></div>'''+checks('visit',inspections)+notes('photo','方角・天気・気になった変化と写真の番号')+notes('keep','残したいもの・使い方')+notes('ask','まだ見ていない場所・相談したいこと')+notes('winter','冬の引き継ぎ・水道や給湯器の確認事項')+roll(['first-survey','shiwa-winter','asbestos-before-diy'])+'</section>'
costtable='<table><thead><tr><th>工事項目</th><th>Ａ社（円）</th><th>Ｂ社（円）</th></tr></thead><tbody>'+''.join(f'<tr><th>{name}</th>'+''.join(f'<td><input id="cost{c}{i}" type="number" min="0" max="999999999" step="1" inputmode="numeric" aria-label="{c}社 {name}" placeholder="未入力" data-field></td>' for c in 'AB')+'</tr>' for i,name in enumerate(cost))+'</tbody></table>'
calc='<section class="deskpanel" data-panel="cost" hidden><h2>二社の工事費を比べる</h2><p>税込の金額を同じ項目に分けて入力してください。見積もりにない項目は空欄にし、費用が発生しないと確認できた場合だけ 0 を入れます。</p>'+costtable+'<div class="output" aria-live="polite">'+row('Ａ社の入力分','costA')+row('Ｂ社の入力分','costB')+row('差額','diff')+'</div><p id="miss"></p>'+notes('comparison','対象範囲の違い・追加費用の条件')+roll(['two-renovation-estimates','shiwa-reuse-grants'])+'</section>'
math='<section class="deskpanel" data-panel="math" hidden><h2>体験会の月間収支</h2><p>月二回、六人ずつの教室を開く場合を例にしました。実際の費用に書き換えて、参加者が減った月も試せます。金額は仮定で、料金の目安ではありません。</p><div class="twofields">'+entry('price','参加費（一人）',3000)+entry('supply','材料費など（一人）',600)+entry('pay','講師謝礼など（一回）',8000)+entry('fixed','毎月の固定費',10000)+entry('events','ひと月の開催回数',2,'回')+entry('people','一回の参加者数',6,'人')+'</div><div class="output" aria-live="polite">'+row('月の売上','sales')+row('月の費用','fees')+row('差し引き','net')+row('費用をまかなう月の延べ人数','needed')+'</div><p>月の売上は参加費と延べ人数の積です。費用には一人分の材料費等を人数分、講師謝礼等を開催回数分、さらに月の固定費を加えます。改修費、税金、減価償却、借入返済は含みません。必要人数は費用から求めた値で、定員を示すものではありません。</p>'+roll(['workshop-math','open-day'])+'</section>'
page('/desk/','現場手帖',start('現場手帖','下見のときも、計画を練るときも。入力内容はこのブラウザに自動保存します。住所や氏名、鍵の情報は書かずにお使いください。')+'''<div class="work"><nav class="tabs"><a href="#look">下見の記録</a><a href="#cost">工事費の比較</a><a href="#math">体験会の収支</a></nav>'''+look+calc+math+f'''<div class="rowlinks"><button class="btn" data-print>{icon("print",18)}印刷・PDF保存</button><button class="linebtn" id="export">記録を書き出す</button><button id="clear">この欄を初期化</button></div><p id="storage" role="status"></p></div></div>''',kind="desk")
def indexentry(k):
 a=articles[k]
 return {'id':k,'title':a['title'],'number':numbers[k],'category':a['cat'],'tags':cats[a['cat']]+'　'+(a['area'] if a['cat'] in ['world','local'] else a['label']),'src':' '.join([kit.get(k,''),a['area'],a['label'],a['intro'],*[' '.join(p) for p in a['body']],*a['tips'],a['stop'],*[r[0] for r in a['refs']]]),'card':card(k)}
(root/'index.json').write_text(J([indexentry(k) for k in groups['all']]))
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{base}{p}</loc><lastmod>{today}</lastmod></url>' for p in sitemap)+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
print('Articles',len(articles),'Sources',len(sources),'Sites',len(set(urllib.parse.urlparse(u).hostname for u in sources)),'Sitemap',len(sitemap),collections.Counter(a['cat'] for a in articles.values()))


from release.launch import finish
finish(root, 'release/art', os.environ.get('TECHO_URL', base+'/'), os.environ.get('TECHO_CANONICAL'))
