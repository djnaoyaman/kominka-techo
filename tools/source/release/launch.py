"""Finish the static edition for a new production build. No connections or secrets."""
import re, json, shutil, html, os, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape
import hashlib, struct
HERE=Path(__file__).resolve().parent
E=lambda v:html.escape(v,quote=True)
J=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
NAME="古民家再生手帖"
GN="https://djnaoyaman.github.io/kominka-techo/"
D={
'':'百年目の、月曜日。古民家を直して使う。障子の一マスから断熱、耐震、改修の費用、国内外の利活用事例まで。部位から探せる古民家再生とリノベーションの専門誌。',
'guide':'古民家を初めて下見する人へ。建物の外から始める観察、立ち入り前の注意、家の部位ごとに確かめることを順に紹介します。',
'cases':'京都の町家、北海道の牛舎、海外の納屋や学校。日本と世界の建物が次の役割を得た経緯を、地域や用途から探せます。',
'desk':'古民家の下見を記録し、二社の工事費を項目ごとに比較する現場手帖。体験教室の月間収支も試算できます。記録はブラウザに保存されます。',
'editors':'古民家再生手帖の編集方針と企画の記録。原資料を選んだ理由、DIYと専門家の仕事の境目、記事の確かめ方を紹介します。',
'saved':'このブラウザにしおりを付けた古民家再生手帖の記事。下見や作業の前に、手順と注意点をもう一度確認できます。',
'sources':'古民家再生手帖の全66記事が参照した176件の資料。行政の手引、建築家の記録、建物の運営者や専門媒体の発信を掲載記事からたどれます。',
'library/start':'古民家再生はどこから始めるか。最初の下見、耐震診断、断熱の範囲、設計者への相談、工事見積もりを扱う入門記事をまとめました。',
'library/diy':'障子やふすまの張り替え、土壁の手入れ、木部の補修。古民家のDIYで使う道具と作業手順、プロに相談する目安をまとめました。',
'library/window':'障子、敷居、木製窓の手入れから、すきま風や寒さの対策まで。昔の建具を生かして暮らすための修繕と断熱の記事です。',
'library/structure':'屋根、柱、梁、土壁、床。古民家の構造と素材に目を向け、雨や湿気の兆候、修繕方法、専門家に相談する目安を探せます。',
'library/use':'古民家で店を開く、宿を営む、月に一度だけ教室を開く。利用人数、費用、必要な確認や手続きから使い方を考えます。',
'library/local':'紫波の商家、京都の町家、江別の農場。日本各地で古い建物を住まいの先へと使い継いだ八つの事例を、原資料とともに紹介します。',
'library/world':'納屋を録音室に、豚舎を展示室に。海外で古い建物を再生した19の事例を訪ね、日本の古民家に生かせる工夫と条件を考えます。',
'library/all':'古民家再生手帖の全66記事を、写真と見出しで一覧できます。DIY、構造、建具、利活用、国内外の事例をキーワードで絞り込めます。'}
def button(cap,what):
 return f'<button type="button" data-canonical="{what}">{cap}</button>'
def dialog(ident,title,body):
 return f'<dialog class="edition-dialog" id="{ident}" aria-label="{title}"><div class="dialogtop"><b>{title}</b><button type="button" data-close aria-label="閉じる">✕</button></div>{body}</dialog>'
def extras(analytics,share):
  info='<h3>ホーム画面に追加する</h3><p>iPhoneではSafariの共有メニューから「ホーム画面に追加」を選びます。AndroidではChromeのメニューから「ホーム画面に追加」または「アプリをインストール」を選びます。</p><button id="install-device" class="btn" hidden>この端末に追加する</button><h3>読みかけに、しおりを。</h3><p>記事のしおりを押すと、下の「保存」から開けます。ブラウザのお気に入りに登録する場合は、共有メニューやアドレスバーの星印を使ってください。</p><h3>記録の保存先</h3><p>しおり、チェック欄、現場手帖の記録は、このサイトを開いたブラウザに保存します。端末や閲覧先のドメインが変わると共有されません。大切な記録は現場手帖で書き出しておいてください。</p>'
  if analytics:
   info+='<section id="mina-privacy"><h3>アクセス解析の設定</h3><p>記事の改善に役立てるため、同意した場合のみGoogle アナリティクスを使い、ページの閲覧や共有などを集計します。検索語や現場手帖への入力内容は解析に使いません。設定はいつでも変更できます。</p><label><input type="checkbox" id="mina-consent">アクセス解析に協力する</label><p role="status" id="mina-consent-status">オフ</p></section>'
  tools=button('共有する','native')+button('リンクをコピー','copy') if share else ''
  nav='<div class="edition-tools">'+tools+'<button type="button" data-open="addhome" aria-haspopup="dialog">保存方法・設定</button><a href="#top">先頭へ ↑</a></div>'
  dialogs=dialog('addhome','保存方法・設定',info)+dialog('copy-url','リンクをコピー','<p>下のリンクを選んでコピーしてください。</p><input id="plain-link" aria-label="このページのURL" readonly>')
  return nav,dialogs
def finish(folder,assetdir,base,canonical=None):
 folder=Path(folder)
 canonical=canonical or base
 prefix=urlsplit(base).path
 analytics=base==GN
 manifest={'id':prefix,'start_url':prefix,'scope':prefix,'lang':'ja','name':NAME,'short_name':NAME,'description':D[''],'display':'standalone','background_color':'#ffffff','theme_color':'#ffffff','icons':[{'src':prefix+name+'.png','type':'image/png','sizes':str(n)+'x'+str(n),'purpose':purpose} for name,n,purpose in (('icon-192',192,'any'),('icon-512',512,'any'),('icon-maskable-512',512,'maskable'))]}
 shutil.copytree(assetdir,folder,dirs_exist_ok=True)
 (folder/'manifest.webmanifest').write_text(J(manifest))
 (folder/'.nojekyll').touch()
 # Asset templates remain independent of the destination path between builds.
 raw=Path(HERE/'base.css').read_text()+'\n'+(HERE/'extras.css').read_text()
 (folder/'style.css').write_text(raw.replace('url(/','url('+prefix))
 code=(HERE/'base.js').read_text().replace("'/read/'","'"+prefix+"read/'").replace("'/index.json'","'"+prefix+"index.json'")
 # Filters stay in memory. Never persist free text in shared links or analytics.
 code=code.replace("if(fil.value)url.searchParams.set('q',fil.value);else url.searchParams.delete('q');","url.searchParams.delete('q');")
 (folder/'app.js').write_text(code)
 (folder/'extras.js').write_text((HERE/'extras.js').read_text())
 local=lambda s:re.sub(r'((?:href|src|srcset)=")/(?!/)',lambda m:m[1]+prefix,s)
 cards=json.loads((folder/'index.json').read_text())
 for c in cards:c['card']=local(c['card'])
 (folder/'index.json').write_text(J(cards))
 cards={c['id']:c for c in cards}
 catalog=[];registry=[];summaries=[];dup=set();digs=set()
 pages=sorted(folder.rglob('index.html'))
 assert len(pages)==81
 origin=canonical.rstrip('/')
 for f in [folder/'404.html']+pages:
  missing=f.name=='404.html'
  rel=f.relative_to(folder).as_posix()
  stem=rel.removesuffix('index.html').strip('/')
  path=(stem+'/' if stem else '') if not missing else '404.html'
  old=(f if not missing else folder/'index.html').read_text()
  body=old.split('</head>',1)[1]
  if missing:
   body=re.sub(r'<main id="content">.*?</main>','<main id="content" class="wrap notfound"><p lang="en">404</p><h1>お探しのページが見つかりません。</h1><p>表紙に戻るか、記事一覧からお探しください。</p><div class="rowlinks"><a class="btn" href="/">表紙へ</a><a class="linebtn" href="/library/all/">記事一覧を開く</a></div></main>',body,flags=re.S).replace('class="front ','class="missing ')
  url=canonical+path
  slug=stem.replace('/','-') or 'home'
  img='og/'+slug+'.png'
  doc_title=html.unescape(re.search('<title>(.*?)</title>',old)[1]) if not missing else 'ページが見つかりません｜'+NAME
  article=stem.startswith('read/')
  entry=cards.get(stem.split('/')[-1]) if article else None
  desc=html.unescape(re.search('<meta name="description" content="(.*?)">',old)[1]) if article else D.get(stem,'お探しのページが見つかりません。古民家再生手帖の表紙と記事一覧からお探しください。')
  indexable=stem not in ('saved','404.html')
  measure=analytics and indexable
  nav,dialogs=extras(measure,indexable)
  body=body.replace('<body class="','<body id="top" tabindex="-1" class="',1).replace('<div class="credit">',nav+'<div class="credit">').replace('</body>',dialogs+'</body>')
  if article:
   body=body.replace('</button></div>\n <section id="refs"','</button>'+button('記事を共有','native')+'</div>\n <section id="refs"')
  css_allow="default-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-src 'none'; font-src 'self'; style-src 'self' 'unsafe-inline'; "
  csp=css_allow+("script-src 'self' https://www.googletagmanager.com; connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; img-src 'self' data: https://*.google-analytics.com https://www.googletagmanager.com" if measure else "script-src 'self'; img-src 'self' data:")
  head=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{csp}"><meta name="referrer" content="no-referrer">
<title>{E(doc_title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{'index,follow,max-image-preview:large' if indexable else 'noindex,follow'}">
<meta name="theme-color" content="#ffffff"><meta name="apple-mobile-web-app-title" content="{NAME}"><link rel="manifest" href="/manifest.webmanifest"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.png" type="image/png" sizes="32x32"><link rel="icon" href="/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" sizes="180x180" href="/logo/touch.png"><link rel="mask-icon" href="/mask-icon.svg" color="#080808">'''
  if not missing:
   alt=(f'記事 #{entry["number"]}　' if entry else '')+doc_title
   head+=f'''<link rel="canonical" href="{url}"><meta property="og:title" content="{E(doc_title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="ja_JP"><meta property="og:url" content="{url}"><meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:image" content="{canonical+img}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(doc_title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{canonical+img}"><meta name="twitter:image:alt" content="{E(alt)}">'''
   ld=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',old,re.S)[1])
   kind={'':'WebSite','guide':'WebPage','desk':'WebPage','editors':'AboutPage','saved':'WebPage'}.get(stem,'Article' if article else 'CollectionPage')
   ld.update({'@type':kind,'url':url,'name':doc_title,'description':desc,'image':{'@type':'ImageObject','url':canonical+img,'width':1200,'height':630,'caption':alt},'publisher':{'@type':'Organization','name':NAME,'url':canonical}})
   if stem:ld['isPartOf']={'@type':'WebSite','name':NAME,'url':canonical}
   if article:ld.update(mainEntityOfPage=url,dateModified='2026-12-28')
   head+='<script type="application/ld+json">'+J(ld)+'</script>'
   h1=html.unescape(re.sub('<[^>]*>',' ',re.search('<h1[^>]*>(.*?)</h1>',body,re.S)[1])).strip()
   image=(folder/img).read_bytes()
   assert image[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',image[16:24])==(1200,630)
   dig=hashlib.sha256(image).hexdigest()
   assert dig not in digs
   digs.add(dig)
   for kind,v in [('title',doc_title),('description',desc),('url',url)]:
    assert (kind,v) not in dup,(kind,v)
    dup.add((kind,v))
   catalog.append(dict(url=url,title=doc_title,description=desc,h1=h1,policy='index' if indexable else 'utility',image=canonical+img,alt=alt))
   if measure:
    registry.append([prefix+path,dict(site_id='kominka_techo',site_category='lifestyle',page_title=doc_title,content_group=entry['category'] if entry else (slug if stem else 'home'),content_id=entry['id'] if entry else slug)])
   if article:
    sections=re.findall(r'<section id="part[0-9]"><h2>(.*?)</h2><p>(.*?)</p>',body,re.S)
    stop=re.search(r'<div class="caution"><b>.*?</b>(.*?)</div>',body,re.S)[1]
    assert len(sections)==3
    summaries.append('## '+ld['headline']+'\n'+url+'\n\n'+desc+'\n\n'+html.unescape(stop)+'\n\n'+'\n\n'.join('### '+html.unescape(a)+'\n'+html.unescape(b) for a,b in sections)+'\n\n出典\n'+'\n'.join('- '+x for x in ld['citation']))
  head+='<link rel="preload" href="/bold.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="/style.css"><script src="/app.js" defer></script><script src="/extras.js" defer></script>'
  if measure:head+='<script src="/mina-measure.js" defer></script>'
  f.write_text(local(head+'</head>'+body))
 assert len(catalog)==len(digs)==81
 if analytics:(folder/'mina-measure.js').write_text((HERE/'measure.in.js').read_text().replace('__PUBLIC_PAGES__',J(registry)))
 sitemap=[c['url'] for c in catalog if c['policy']=='index']
 (folder/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{escape(url)}</loc><lastmod>2026-12-28</lastmod></url>\n' for url in sitemap)+'</urlset>\n')
 (folder/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+canonical+'sitemap.xml\n')
 intro='# 古民家再生手帖\n\n> 古民家の手入れ、改修と利活用を扱う日本語の専門誌です。作業前の注意点と各記事の出典をあわせてご確認ください。\n\n'
 (folder/'llms.txt').write_text(intro+'## 目次と記事\n\n'+''.join('- ['+c['title'].split('｜')[0]+']('+c['url']+'): '+c['description']+'\n' for c in catalog if c['policy']=='index'))
 (folder/'llms-full.txt').write_text(intro+'\n\n'.join(summaries)+'\n')
 (folder/'edition.json').write_text(J(catalog))
 print(base,len(catalog),'pages,',len(sitemap),'indexed,',len(digs),'unique social cards,',len(summaries),'stories')
if __name__=='__main__':finish(*sys.argv[1:])
