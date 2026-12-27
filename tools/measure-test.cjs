// Offline unit test. All requests are replaced with an in-memory counter.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');
function simulate(mode){
 let requests=[], seen={}, forms={}, stored={'mina:consent:kominka_techo:v1':'granted'};
 const loc={origin:'https://djnaoyaman.github.io',pathname:'/kominka-techo/read/shoji-square/',hash:'',search:''};
 const navigator={};
 if(mode==='private')loc.origin='https://kominka-techo.mossyelf3.chatgpt.site';
 if(mode==='memo')loc.pathname='/kominka-techo/saved/';
 if(mode==='automated')navigator.webdriver=true;
 if(mode==='dnt')navigator.doNotTrack='1';
 if(mode==='optout')stored['mina:opt-out']='1';
 if(mode==='production')stored['mina:production']='1';
 if(mode==='freeText')loc.search='?q=private';
 if(mode==='query')loc.search='?mina_no_track=1';
 if(mode==='default')stored={};
 const events=(k,v)=>{seen[k]=v};
 const doc={getElementById(k){return forms[k]??={addEventListener:events}}, addEventListener:events,querySelector(){return {href:loc.origin+loc.pathname}}, createElement(){return{}},head:{appendChild(a){requests.push(a.src)}}};
 const self={addEventListener:events};self.self=self.top=self;
 vm.runInNewContext(src,{document:doc,location:loc,navigator,localStorage:{getItem:k=>stored[k],setItem:(k,v)=>{stored[k]=v}},window:self,URLSearchParams});
 for(let i=0;i<2;i++)seen.pageshow?.();
 seen['mina:activity']?.({detail:{site_id:'kominka_techo',event:'page_view'}});
 seen['mina:activity']?.({detail:{site_id:'kominka_techo',event:'share',method:'copy_link',query:'DO_NOT_SEND'}});
 const layer=self.dataLayer||[];
 if(mode==='reader'){
  assert.equal(requests.length,1);assert.equal(layer.filter(i=>i[0]==='event'&&i[1]==='page_view'&&i[2].send_to==='G-H8FLV1B8H1').length,1);assert.equal(layer.filter(i=>i[0]==='event'&&i[1]==='share'&&i[2].method==='copy_link').length,1);assert(!JSON.stringify(layer).includes('DO_NOT_SEND'));
  const n=layer.length;stored['mina:opt-out']='1';seen.storage();seen['mina:activity']({detail:{site_id:'kominka_techo',event:'search'}});assert.equal(layer.length,n);
 }else{assert.equal(requests.length,0);assert.equal(layer.length,0)}
}
const cases=['private','memo','automated','dnt','optout','production','freeText','query','default','reader'];
cases.forEach(simulate);console.log('PASS',cases.length,'offline consent and production-exclusion tests, including one simulated page_view.');
