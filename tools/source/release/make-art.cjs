/**
 * Build share art and pinned icons from existing page titles and the official SVG logotype.
 * Requires node with sharp, Liberation Sans and Noto Serif CJK JP Bold.
 * Usage: node make-art.cjs <site-root> <art-output-directory>
 */
const fs=require('node:fs'), path=require('node:path'), sharp=require('sharp');
const source=path.resolve(process.argv[2]),output=path.resolve(process.argv[3]);
const read=p=>fs.readFileSync(path.join(source,p),'utf8');
const out=p=>path.join(output,p);
fs.mkdirSync(out('og'),{recursive:true});
const cards=JSON.parse(read('index.json'));
const channels={
 plan:['A','BASICS','再生の基本','#b8b7bc','M27 12L466 51 493 212 67 249 8 158Z'],
 diy:['B','REPAIR','DIY・修繕','#779bde','M15 47L411 8 492 73 460 245 236 229 52 251 7 198Z'],
 use:['C','NEW USES','利活用・開業','#67c9b0','M9 118C18 43 124 6 300 8S491 93 492 137Q510 247 321 241C187 226 120 284 38 225Q1 188 9 118Z'],
 local:['D','JAPAN','日本の再生事例','#ff96bf','M8 56L112 14 185 42 278 8 382 49 474 19 492 201 367 246 243 223 94 250 11 216Z'],
 world:['E','WORLD','世界の再生事例','#d4e37b','M10 68Q24 -14 148 26Q245 72 388 14Q497 -13 490 114Q505 274 377 246Q290 212 187 240Q-18 294 10 68Z']
};
const breaks='一歩。|だけ、|味。|見本板で|つなぐ、|使う。|迷わない、|曲屋。|もの。|書店は、|ひらく。|決める。|空き家の鍵を|人と、|か。|雪。|人と、|変える。|張り替える、|疑ったら、|味わい、|厨房は、|破れに、|雨漏りか、|片隅で、|する。|敷居、|前に、|通し、|宿泊客。|重さを、|残したい。|馬小屋で|ずつ、|建築確認が|読み直し、|牛舎と、|色を、|前に、|招く。|路地と、|まっすぐに。|見積書、|四室の宿に、|土間へ。|黒ずみ、|補助金、|足元に、|集まる。|ほこりを、|学ぶ、|八棟。|こすれる|入らない。|九十分、|探し、|食堂に。|家に、|縫う、|読書室。|前に、|宿が、|納屋に、|つくり、|運び、|和らげる、'.split('|');
const under='Liberation Sans';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const word=(v,x,y,size,tracking=-.055,jp=false,anchor='start',scale=1)=>`<text font-family="${jp?'Noto Serif CJK JP':under}" font-size="${size}" font-weight="${jp?700:400}" letter-spacing="${size*tracking}" transform="translate(${x} ${y}) scale(${scale} 1)" text-anchor="${anchor}" fill="#080808">${esc(v)}</text>`;
const jp=(s,x,y,size,tracking=-.028)=>word(s,x,y,size,tracking,true);
const logo=(x,y,w)=>`<g transform="translate(${x},${y}) scale(${w/1000})">${read('logo/Kominka-15.svg').match(/<path[\s\S]+?(?=<\/svg>)/)[0]}</g>`;
const line=y=>`<path d="M42 ${y}H1158" stroke="#080808" stroke-width="2.5"/>`;
const sticker=(cat,x,y,w,h)=>`<path transform="translate(${x} ${y}) scale(${w/500} ${h/260})" d="${channels[cat][4]}" fill="${channels[cat][3]}"/>`;
const ink=(w,h,x,y)=>`<g fill="none" stroke-width="2.5" stroke="#080808" transform="translate(${x} ${y})"><path d="M0 0H${w}V${h}H0Z M0 0L${w} ${h}M0 ${h}L${w} 0"/></g>`;
function article(c){
 const [k,label,ja]=channels[c.category];
 const cut=breaks[Number(c.number)-1],end=c.title.indexOf(cut)+cut.length;
 if(end<cut.length)throw Error(c.title);
 const rows=[c.title.slice(0,end),c.title.slice(end)];
 const units=s=>Array.from(s).reduce((n,g)=>n+(g.match(/[0-9]/)?.57:1),0)-(/[。、]$/.test(s)?.52:0);
 const size=Math.min(90,Math.floor(1125/(Math.max(...rows.map(units))*.976)));
 const f={plan:202,diy:202,use:164,local:202,world:194}[c.category];
 return word(label,32,176,f,-.055,false,'start',c.category==='use' ? .895 : 1)+sticker(c.category,814,16,358,190)+word('#'+c.number,984,150,117,-.067,false,'middle')+
 line(224)+jp(rows[0],39,321,size)+jp(rows[1],39,422,size)+line(466)+
 jp(ja,40,561,58)+logo(854,487,304)
}
function home(){
 return word('OLD HOUSES,',32,159,175,-.05,false,'start',1.013)+word('NEW LIVES.',32,307,175,-.05,false,'start',.918)+word('BY HAND.',32,455,175,-.05,false,'start',.96)+
 word('REPAIR AND',800,355,40)+word('DAILY LIFE',800,397,40)+word('IN JAPAN.',800,439,40)+
 line(480)+jp('百年目の、月曜日。',40,578,75)+logo(890,503,268)
}
function section(p){
 const doc=read(p+'/index.html');
 const ja=doc.match(/<h1>([^<]+)<\/h1>/)[1],en=doc.match(/class="poster"[^>]*>([^<]+)</)[1];
 const cat=Object.keys(channels).find(k=>channels[k][1]===en);
 const f=({MATERIALS:191,'FIELD NOTES':174,'START HERE':189,WINDOWS:222,SOURCES:236,EDITORS:251,'NEW USES':214,STORIES:252,PLACES:271,BASICS:274,JAPAN:294,WORLD:275,REPAIR:271,SAVED:291})[en];
 if(!f)throw Error(en);
 const jpSize=Math.min(116,Math.floor(1125/(ja.length*.97)));
 return word(en,30,234,f,-.061)+line(277)+jp(ja,40,414,jpSize)+line(466)+logo(854,487,304)+
 (cat?sticker(cat,40,490,200,102)+word(channels[cat][0],135,573,89,-.05,false,'middle'):ink(210,91,42,500))
}
function wrap(content){return Buffer.from('<svg width="1200" height="630" viewBox="0 0 1200 630" xmlns="http://www.w3.org/2000/svg"><rect width="1200" height="630" fill="white"/>'+content+'</svg>')}
async function save(name,body){
 const buf=wrap(body);
 const ok=await sharp(buf).toColourspace('srgb').png({palette:true,colours:48,dither:0,effort:2,compressionLevel:9}).toFile(out('og/'+name+'.png'));
}
async function icons(){
 const svg=read('mark.svg');
 const glyph=svg.match(/<path fill="white"[^>]+\/>/)[0];
 const mono=svg.replace(/<path fill="#080808"[^>]+\/>/,'').replace('fill="white"','fill="#000"');
 fs.writeFileSync(out('mask-icon.svg'),mono);
 const safe=svg.replace(glyph,'<g transform="translate(16 16) scale(.875)">'+glyph+'</g>');
 const render=(src,size)=>sharp(Buffer.from(src),{density:288}).resize(size,size,{kernel:sharp.kernel.lanczos3}).flatten({background:'#080808'}).png({palette:true,colours:128,dither:0}).toBuffer();
 let data=[];
 for(let n of [16,32,48,192,512]){
  const image=await render(svg,n);
  if(n<=48)data.push([n,image]);
  if(n===32||n>=192)fs.writeFileSync(out(n===32?'favicon.png':('icon-'+n+'.png')),image)
 }
 fs.writeFileSync(out('icon-maskable-512.png'),await render(safe,512));
 const table=Buffer.alloc(6+16*data.length);
 table.writeUInt16LE(1,2);table.writeUInt16LE(data.length,4);
 let pos=table.length;data.forEach(([n,image],i)=>{
  const j=6+16*i;table[j]=table[j+1]=n;table.writeUInt16LE(1,j+4);table.writeUInt16LE(32,j+6);table.writeUInt32LE(image.length,j+8);table.writeUInt32LE(pos,j+12);pos+=image.length;
 });
 fs.writeFileSync(out('favicon.ico'),Buffer.concat([table,...data.map(([n,b])=>b)]));
}
(async()=>{
 await icons();
 await save('home',home());
 for(let c of cards)await save('read-'+c.id,article(c));
 for(let p of ['guide','cases','editors','sources','saved','desk','library/all','library/window','library/structure','library/use','library/diy','library/start','library/world','library/local'])await save(p.replaceAll('/','-'),section(p));
})().catch(e=>{console.error(e);process.exitCode=1})
