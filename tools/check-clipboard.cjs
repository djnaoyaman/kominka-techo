const {readFileSync}=require('fs'),{runInNewContext}=require('vm'),{strict:assert}=require('assert');
const path="./";
const catalog=JSON.parse(readFileSync(path+'edition.json'));
const js=readFileSync(path+'extras.js','utf8');
async function test(){
 let n=0;
 for(const row of catalog.filter(r=>r.policy==='index')){
  let output=null, click;
  const field={}, msg={classList:{add(){},remove(){}}};
  const controls=[{dataset:{canonical:'copy'},addEventListener:(name,action)=>click=action}];
  const doc={title:row.title,querySelector(sel){return sel==='#toast'?msg:sel==='link[rel=canonical]'?{href:row.url}:null},querySelectorAll(sel){return sel==='[data-canonical]'?controls:[]},dispatchEvent(){}};
  runInNewContext(js,{document:doc,navigator:{clipboard:{writeText(s){output=s;}}},window:{addEventListener(){}},CustomEvent:class{},clearTimeout(){},setTimeout(){}});
  await click();
  assert.equal(output,row.url);assert.equal(msg.textContent,'リンクをコピーしました');n++
 }
 console.log('PASS: clipboard API passed all',n,'canonical URLs without query strings.');
}
test()
