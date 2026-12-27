'use strict';
(()=>{
const $=(q,c=document)=>c.querySelector(q), all=(q,c=document)=>Array.from(c.querySelectorAll(q));
const show=(node,flag)=>node.hidden=!flag;
const headline=$('.headline');
if(headline){
 const lines=all('span',headline),box=headline.parentElement,phone=matchMedia('(max-width:800px)');
 // Balance the three lines against the adjacent note, including across font swaps.
 function fit(){
  const ratios=phone.matches?[1.008,.812,.665]:[1.008,.735,.577];
  const width=box.clientWidth;
  const sizes=lines.map(line=>line.offsetWidth);
  if(!width||sizes.some(w=>!w))return;
  lines.forEach((line,i)=>line.style.transform='scaleX('+(width*ratios[i]/sizes[i])+')')
 }
 fit();
 if('ResizeObserver' in window){new ResizeObserver(fit).observe(box)}
 else window.addEventListener('resize',fit);
 document.fonts?.ready.then(fit);
 const fromPlan=()=>{if(location.hash==='#house'&&!$('#parts').open)$('#parts').showModal()};
 fromPlan();window.addEventListener('hashchange',fromPlan);
}
let t;
function message(s){let n=$('#toast');n.textContent=s;n.classList.add('shown');clearTimeout(t);t=setTimeout(()=>n.classList.remove('shown'),2200)}
const pref='kt1.';
let mem={},volatile=false;
function get(k){try{return JSON.parse(localStorage.getItem(pref+k)??'null')??mem[k]}catch{return mem[k]}}
function put(k,v){mem[k]=v;try{localStorage.setItem(pref+k,JSON.stringify(v))}catch{volatile=true;message('保存領域が使えません。必要な記録は書き出してください。')}}
let saved=get('marks')||[];
if(!Array.isArray(saved))saved=[];
all('.dock a').forEach(a=>{if(a.pathname===location.pathname&&!a.hash)a.setAttribute('aria-current','page')});
document.addEventListener('click',e=>{
 if(e.target.closest('dialog a'))e.target.closest('dialog').close();
 if(e.target.closest('.mini-index a'))e.target.closest('details').open=false;
});
window.addEventListener('storage',e=>{if(e.key===pref+'marks'){saved=get('marks')||[];savedPage()}});

let idx;
const db=()=>idx??=(fetch('/index.json').then(r=>{if(!r.ok)throw Error('Index unavailable');return r.json()}).catch(e=>{idx=null;throw e}));
const toggleSaved=()=>{
 all('[data-save]').forEach(b=>{let on=saved.includes(b.dataset.save);b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',on?'保存を解除':'記事を保存');let n=$('span',b);if(n)n.textContent=on?'保存済み':'記事を保存'});
 $('.saved-link').classList.toggle('has-saves',saved.length>0);
};
async function savedPage(){
 if(document.body.classList.contains('bookmarks')){
  try{const entries=await db();$('.grid').innerHTML=saved.map(k=>entries.find(a=>a.id===k)?.card||'').join('');show($('.empty'),!$('.grid').children.length)}
  catch{$('.grid').textContent='記事を読み込めませんでした。ページを再読み込みしてください。'}
 }
 toggleSaved();
}
savedPage();
window.addEventListener('pageshow',e=>{if(e.persisted){saved=get('marks')||[];savedPage()}});
document.addEventListener('click',e=>{
 let s=e.target.closest('[data-save]');
 if(s){let k=s.dataset.save;const on=!saved.includes(k);saved=on?[k,...saved]:saved.filter(x=>x!==k);put('marks',saved);if(!volatile)message(on?'記事を保存しました':'保存を解除しました');savedPage()}
 let b=e.target.closest('[data-open]');
 if(b){let d=document.getElementById(b.dataset.open);d.showModal();if(d.id==='finder'){$('input',d).focus();search()}}
 if(e.target.closest('[data-close]')||e.target.tagName==='DIALOG'&&!(e.clientX>=e.target.getBoundingClientRect().left&&e.clientX<=e.target.getBoundingClientRect().right&&e.clientY>=e.target.getBoundingClientRect().top&&e.clientY<=e.target.getBoundingClientRect().bottom))e.target.closest('dialog')?.close();
 if(e.target.closest('[data-print]'))window.print();
});
all('dialog').forEach(d=>d.addEventListener('close',()=>{d.scrollTop=0}));
const simplify=s=>s.normalize('NFKC').toLowerCase().replace(/しょうじ/g,'障子').replace(/フスマ|襖/g,'ふすま').replace(/リノベーション/g,'改修').replace(/しっくい/g,'漆喰').replace(/アスベスト/g,'石綿').replace(/雨樋/g,'雨どい').replace(/隙間/g,'すきま').replace(/床板/g,'板の間');
const tokens=s=>simplify(s).trim().split(/\s+/).filter(Boolean);
function rank(a,words){
 const h=simplify(a.title),t=simplify(a.tags+' #'+a.number),s=simplify(a.src);
 if(!words.every(w=>h.includes(w)||t.includes(w)||s.includes(w)))return -1;
 return words.reduce((r,w)=>r+(h.includes(w)?8:0)+(t.includes(w)?3:0),0)
}
let seq=0;
async function search(){
 let id=++seq,d=$('#finder'),q=tokens($('input',d).value),target=$('.hits',d);
 try{
 const data=await db();if(id!==seq)return;
 const hits=data.map(a=>[a,rank(a,q)]).filter(([,r])=>r>=0).sort((a,b)=>b[1]-a[1]);
 $('.count',d).textContent=q.length?hits.length+'件の記事':'おすすめの記事';
 target.replaceChildren();
 for(const [x] of q.length?hits:hits.slice(0,6)){
  const a=document.createElement('a');a.className='hit cat-'+x.category;a.href='/read/'+x.id+'/';
  const m=document.createElement('small');m.textContent='#'+x.number+'　'+x.tags;a.append(m,document.createTextNode(x.title));target.append(a)
 }
 if(!hits.length)target.textContent='該当する記事はありません。短い語句でもう一度お試しください。';
 }catch{target.textContent='記事を読み込めませんでした。もう一度お試しください。'}
}
$('#finder input').addEventListener('input',search);
all('[data-word]').forEach(b=>b.onclick=()=>{$('#finder input').value=b.dataset.word;search()});
const fil=$('.filterbox input');
if(fil){
 const items=all('.source-item,main .grid [data-id],main .listing [data-id]');
 let entries;
 async function apply(){
  const url=new URL(location.href);
  if(fil.value)url.searchParams.set('q',fil.value);else url.searchParams.delete('q');
  if(url.href!==location.href)history.replaceState(history.state,'',url);

  if(!entries&&!document.body.classList.contains('sources')){try{entries=await db()}catch{}}
  const query=tokens(fil.value);
  let n=0;
  for(const el of items){
   let row=entries?.find(a=>a.id===el.dataset.id);
   const ok=row?rank(row,query)>=0:query.every(w=>simplify(el.textContent).includes(w));
   show(el,ok);if(ok)n++
  }
  $('.filterbox .count').textContent=(query.length?'':'全')+n+'件';
  show($('#nohit')||$('.source-list+.empty'),!n)
 }
 fil.value=new URL(location.href).searchParams.get('q')||fil.value;
 fil.addEventListener('input',apply);
 window.addEventListener('pageshow',()=>{if(fil.value)apply()})
}
all('[data-check]').forEach(b=>{b.checked=!!get(b.dataset.check);b.onchange=()=>put(b.dataset.check,b.checked)});
if(!document.body.classList.contains('desk'))return;
const panels=all('[data-panel]');
const money=x=>x.toLocaleString('ja-JP')+'円';
const text=(id,s)=>document.getElementById(id).textContent=s;
const panel=()=>$('.deskpanel:not([hidden])');
const inputs=p=>all('[data-field],[data-check]',p);
function tab(){
 let h=location.hash.slice(1);if(!['look','math','cost'].includes(h))h='look';
 panels.forEach(p=>show(p,p.dataset.panel===h));all('.tabs a').forEach(b=>{b.classList.toggle('active',b.hash==='#'+h);if(b.hash==='#'+h)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});text('storage','')
}
function calc(){
 let sum=[],missing=0,bad=false;
 for(let c of ['A','B']){
  const f=all('input[id^=cost'+c+']');let filled=f.filter(x=>x.value!=='');
  missing+=f.length-filled.length;
  let n=filled.reduce((r,x)=>r+Number(x.value),0);sum.push(n);
  let inv=f.some(x=>!x.validity.valid);bad||=inv;
  text('cost'+c,inv?'入力を確認':filled.length?money(n):'未入力')
 }
 text('diff',bad||missing?'比較保留':sum[0]===sum[1]?'同額':(sum[0]>sum[1]?'Ａ社が':'Ｂ社が')+money(Math.abs(sum[0]-sum[1]))+'高い');
 text('miss',bad?'0〜999,999,999の整数で入力してください。':missing?'未入力は'+missing+'か所です。すべての金額を確認すると差額を表示します。':'項目の範囲や数量、保証も比較しましょう。');
 let args=all('[data-panel=math] input');
 if(args.some(n=>!n.validity.valid||!n.value)){['sales','fees','net','needed'].forEach(k=>text(k,'—'));text('net','0以上の整数で全項目を入力');return}
 const [p,m,t,f,a,b]=args.map(i=>Number(i.value));
 const rev=p*a*b,cost=m*a*b+t*a+f,fix=t*a+f;
 text('sales',money(rev));text('fees',money(cost));text('net',money(rev-cost));text('needed',!fix?'0人':p<=m?'この参加費では不足':!a?'開催なし':Math.ceil(fix/(p-m)).toLocaleString('ja-JP')+'人');
}
all('[data-field]').forEach(n=>{
 const v=get('field.'+n.id);if(v!==undefined)n.value=v;
 n.oninput=()=>{put('field.'+n.id,n.value);calc();text('storage',volatile?'このブラウザには保存できません。書き出してお控えください。':'このブラウザに保存しました')}
});
$('#clear').onclick=()=>{
 if(!confirm('表示中の欄を初期状態に戻しますか？'))return;
 for(const n of inputs(panel())){if(n.type==='checkbox'){n.checked=false;put(n.dataset.check,false)}else{n.value=n.defaultValue;put('field.'+n.id,n.value)}}calc();text('storage','表示中の欄を初期化しました。')
};
$('#export').onclick=()=>{
 const p=panel();let result='古民家再生手帖　'+$('h2',p).innerText+'\n\n';
 for(const n of inputs(p)){
 let label=n.getAttribute('aria-label')||n.closest('label').firstChild.textContent||n.closest('label').innerText;
 result+=label.trim()+'　'+(n.type==='checkbox'?n.checked?'確認済み':'未確認':n.value||'未入力')+(n.type==='number'&&n.value?(n.closest('span')?.innerText?.trim()||'円'):'')+'\n'
 }
 if($('.output',p))result+='\n'+$('.output',p).innerText;
 let url=URL.createObjectURL(new Blob(['\uFEFF',result],{type:'text/plain;charset=utf-8'})),a=document.createElement('a');a.href=url;a.download='古民家再生手帖-'+$('h2',p).textContent+'.txt';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000)
};
tab();window.addEventListener('hashchange',tab);calc();
const undoPrint=[];
window.addEventListener('beforeprint',()=>{
 for(const box of all('textarea',panel())){
  const line=document.createElement('div');line.textContent=box.value||'（未入力）';line.style.cssText='white-space:pre-wrap;overflow-wrap:anywhere;border:1px solid;padding:6pt;margin:4pt 0 9pt;font-size:10pt';
  box.after(line);box.hidden=true;undoPrint.push(()=>{line.remove();box.hidden=false})
 }
});
window.addEventListener('afterprint',()=>{while(undoPrint.length)undoPrint.pop()()});
})();

document.querySelectorAll('[data-part]').forEach(b=>b.addEventListener('click',()=>{
 const el=b.closest('.explorer'),id=b.dataset.part;
 el.querySelectorAll('[data-part]').forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.part===id)));
 el.querySelectorAll('[data-info]').forEach(div=>div.hidden=div.dataset.info!==id)
}));
