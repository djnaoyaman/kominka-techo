/** Usage: node check-art.cjs <site-root> <art-output-directory> [optional contact sheet path] */
const fs=require('node:fs'),path=require('node:path'), sharp=require('sharp'),assert=require('node:assert/strict');
const source=path.resolve(process.argv[2]),dest=path.resolve(process.argv[3]), proof=process.argv[4];
const files=fs.readdirSync(source,{recursive:true,withFileTypes:true})
.filter(e=>e.name==='index.html'&&e.isFile()).map(e=>(path.relative(source,e.parentPath).split(path.sep).join('-')||'home')+'.png').sort();
const observed=fs.readdirSync(path.join(dest,'og')).filter(a=>a.endsWith('.png')).sort();
assert.equal(files.length,81);
assert.deepEqual(files,observed);
async function verify(){
 const seen=new Set(), samples=[],bounds=[];
 const cards=JSON.parse(fs.readFileSync(path.join(source,'index.json'),'utf8'));
 const sorted=[...files.filter(f=>!f.startsWith('read-')),...cards.map(c=>'read-'+c.id+'.png')];
 for(const [ix,name] of sorted.entries()){
  const src=fs.readFileSync(path.join(dest,'og',name));
  const img=sharp(src),meta=await img.metadata();
  assert.deepEqual([meta.format,meta.width,meta.height],['png',1200,630]);
  const bitmap=await img.removeAlpha().greyscale().raw().toBuffer();
  const digest=require('node:crypto').createHash('sha256').update(bitmap).digest('hex');
  assert(!seen.has(digest),name);seen.add(digest);
  const borders=[960,960,960,960];
  for(let y=0;y<630;y++)for(let x=0;x<1200;x++){
   if(bitmap[1200*y+x]<223){
    borders[0]=Math.min(borders[0],x);
    borders[1]=Math.min(borders[1],1199-x);
    borders[2]=Math.min(borders[2],y);
    borders[3]=Math.min(borders[3],629-y)
   }
  }
  bounds.push(borders);
  if(Math.min(...borders)<12)console.error(name,borders);
  if(proof&&ix>=15)samples.push({input:await sharp(src).resize(320,168).png().toBuffer(),left:((ix-15)%4)*324,top:Math.floor((ix-15)/4)*172});
 }
 for(const [file,n] of [['favicon.png',32],['icon-192.png',192],['icon-512.png',512],['icon-maskable-512.png',512]]){
  const m=await sharp(path.join(dest,file)).metadata();
  assert.deepEqual([m.format,m.width,m.height],['png',n,n]);
 }
 const ico=fs.readFileSync(path.join(dest,'favicon.ico'));
 assert.equal(ico.readUInt16LE(4),3);
 assert.deepEqual([ico[6],ico[22],ico[38]],[16,32,48]);
 assert.match(fs.readFileSync(path.join(dest,'mask-icon.svg'),'utf8'),/fill="#000"/);
 console.log(JSON.stringify({unique:seen.size,edges:[0,1,2,3].map(i=>Math.min(...bounds.map(b=>b[i]))),icons:6}));
 assert(bounds.every(b=>Math.min(...b)>=12),'check edges');
 if(proof)await sharp({create:{width:1296,height:2924,channels:3,background:'#9e9e9e'}}).composite(samples).jpeg({quality:91}).toFile(proof);
}
verify().catch(e=>{console.error(e);process.exitCode=1});
