"""The cover, category key and the permanent issue numbers."""
SECTIONS={
 'plan':('A','start','BASICS','再生の基本'),
 'diy':('B','diy','REPAIR','DIY・修繕'),
 'use':('C','use','NEW USES','利活用・開業'),
 'local':('D','local','JAPAN','日本の再生事例'),
 'world':('E','world','WORLD','世界の再生事例'),
}
SHAPES={
 'plan':'M27 12L466 51 493 212 67 249 8 158Z',
 'diy':'M15 47L411 8 492 73 460 245 236 229 52 251 7 198Z',
 'use':'M9 118C18 43 124 6 300 8S491 93 492 137Q510 247 321 241C187 226 120 284 38 225Q1 188 9 118Z',
 'local':'M8 56L112 14 185 42 278 8 382 49 474 19 492 201 367 246 243 223 94 250 11 216Z',
 'world':'M10 68Q24 -14 148 26Q245 72 388 14Q497 -13 490 114Q505 274 377 246Q290 212 187 240Q-18 294 10 68Z',
}
def shape(c):
 return f'<svg class="contour" viewBox="0 0 500 260" preserveAspectRatio="none" aria-hidden="true"><path d="{SHAPES[c]}"/></svg>'

def rule():
 return '<svg class="cross" viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0L200 100M200 0L0 100"/></svg>'

def window():
 return '<span class="pane" aria-hidden="true">'+''.join('<i>'+(rule() if i==6 else '')+'</i>' for i in range(8))+'</span>'

def top():
 return f"""<section class="folio">
 <div class="type-block">
  <h1 class="headline" aria-label="古民家再生手帖　OLD HOUSES, NEW LIVES. BY HAND."><span lang="en" class="l1">OLD HOUSES,</span><span lang="en" class="l2">NEW LIVES.</span><span lang="en" class="l3">BY HAND.</span></h1>
  <p class="side-type" lang="en"><span>A JOURNAL OF</span>REPAIR AND<br>DAILY LIFE<br>IN JAPAN.</p>
  <a href="/read/shoji-square/" class="cross-link" aria-label="破れた障子紙の張り替え方を読む">{rule()}{window()}</a>
 </div>
 <div class="spread">
  <a href="/read/shoji-square/" class="paper-photo" aria-label="障子を、一マスだけ。"><img src="/img/shoji.webp" width="1536" height="1024" alt="紙の破れから光の差す障子のイメージ" fetchpriority="high"></a>
  <p class="motto">百年目の、月曜日。<br>古民家を直して使う。</p>
  <p lang="en" class="paper-type">ONE SQUARE<br>OF WASHI</p>
 </div>
 <div class="lead-columns">
  <div class="story-start"><h2><a href="/read/shoji-square/">障子を、<wbr>一マスだけ。</a></h2>
   <p>下から二段目。そこだけ光がまぶしい。<br><span>障子用のりで張った和紙なら、</span><span>紙がまだ丈夫なうちに、</span>破れた一マスだけ張り替えられる。</p>
   <a class="inline-link" href="/read/shoji-square/">張り替え方を読む</a>
  </div>
  <div class="paper-notes" lang="en"><h2>REPAIR NOTES. PAPER AND LIGHT.</h2>
   <p>A tear in the paper lets in a little too much light. One square of washi will do. Hold it up to the window. The first thing to match is the white.</p>
   <p>Tomorrow morning, see if you can find the square you mended.</p>
  </div>
  <a class="diagram" href="/read/shoji-square/" aria-label="障子の一マスを直す">{window()}</a>
 </div></section>"""

picks=[
 ('first-survey','Before You<br>Enter','鍵をもらった。<wbr>まだ入らない。','まずは門の外から一枚。屋根の端から端まで。'),
 ('shoji-square','Paper and<br>Light','障子を、一マスだけ。','白い紙を買いに来た。白が、こんなにある。'),
 ('hizume-hirai','Midnight<br>Onigiri','おむすび百個を<wbr>握った夜。','午前零時、厨房を借りた。岩手県紫波町、日詰平井邸の話。'),
 ('workshop-math','Room<br>for Six','六人の教室。<wbr>二人、休む。','椅子は足りている。さて、お金は。'),
 ('music-barn','After the Take','納屋の録音室と、<wbr>隣の寝室。','音を止めた。玄関で、さっきの曲の話が始まった。')
]
def front(articles,nums,ids,counts,dlink,findbox):
 frames=''
 for k,en,ja,note in picks:
  a=articles[k];c=a['cat']
  frames+=f"""<a href="/read/{k}/" class="feature-item cat-{c}">
  {shape(c)}
  <span class="story-no" lang="en">#{nums[k]}</span>
  <span class="channel">{SECTIONS[c][3]}</span>
  <span class="en-title" lang="en">{en}</span>
  <span class="ja-title">{ja}</span>
  <span class="micro">{note}</span></a>"""
 index=''.join(f'<a class="cat-{c}" href="/library/{slug}/"><span>{letter}</span><strong>{name}</strong><span lang="en">{en}</span>{shape(c)}<b>{counts[c]:02}</b></a>' for c,(letter,slug,en,name) in SECTIONS.items())
 items=''.join(f'<a data-id="{k}" href="/read/{k}/" class="cat-{articles[k]["cat"]}"><span>#{nums[k]}</span><b>{articles[k]["title"]}</b></a>' for k in ids)
 return top()+f"""<section id="features" class="features">
 <h2 class="jumbo" aria-label="巻頭特集 5本"><span lang="en">HIGH</span><small>巻頭特集</small><span>#05</span><span lang="en">LIGHTS</span></h2>
 <div class="frames">{frames}</div></section>
 <section class="contents" id="contents">
 <h2 class="bill"><span lang="en">INDEX</span><small>テーマ別目次</small><span>#66</span></h2>
 <div class="directory">{index}</div>
 <nav class="cross-index" aria-label="テーマを横断して探す"><a href="/library/structure/">構造・素材</a><a href="/library/window/">建具・断熱</a><a href="/cases/">地域から探す</a><button data-open="parts">部位から探す</button><a href="/guide/">はじめての方へ</a></nav>
 </section>
 <section class="catalog" id="stories">
 <h2 class="bill"><span lang="en">STORIES</span><small>記事一覧</small></h2>
 <div class="filterbox">{findbox()}<span class="count" role="status">全66件</span><a href="/library/all/" class="inline-link">写真付きで見る</a></div>
 <div class="listing">{items}</div><p id="nohit" hidden>該当する記事がありません。短い語句でお試しください。</p>
 </section>{dlink}
 <div class="end-notes"><a href="/sources/"><span lang="en">SOURCES</span><b>資料室</b></a><a href="/editors/"><span lang="en">EDITORS</span><b>編集会議と方針</b></a></div>"""

def field_notes():
 return """<section class="field-notes">
 <div><h2 lang="en">FIELD NOTES</h2><a class="field-link" href="/desk/">現場手帖</a></div>
 <div class="field-copy"><a href="/desk/" tabindex="-1" aria-hidden="true"><img src="/img/techo.webp" loading="lazy" width="1536" height="1024" alt=""></a>
 <div><p>柱の寸法。大工さんの電話番号。<br>帰りに寄った蕎麦屋の名前。<br>後でいちばん探すのは、たぶん、三つ目。</p>
 <nav aria-label="現場手帖の道具"><a href="/desk/#look">下見を記録する</a><a href="/desk/#cost">工事費を比較する</a><a href="/desk/#math">体験会の収支を試す</a></nav></div></div>
 </section>"""

