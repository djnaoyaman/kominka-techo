// Run: node tools/measure-test.cjs mina-measure.js
// Offline VM. The script element is inert. Neither GTM nor any network API is loaded.
'use strict';
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const assert = require('node:assert/strict');
const filename = path.resolve(process.argv[2] || 'mina-measure.js');
const root = process.argv[3] ? path.resolve(process.argv[3]) : path.dirname(filename);
const read = p => fs.readFileSync(path.join(root, p), 'utf8');
const pages = JSON.parse(read('edition.json')).filter(p => p.policy === 'index');
const content = new Map(JSON.parse(read('index.json')).map(p => [p.id, p.category]));
const code = fs.readFileSync(filename, 'utf8');
const program = new vm.Script(code, { filename });
const GA = 'G-H8FLV1B8H1', GTM = 'GTM-5C8NB8QH';
const origin = 'https://djnaoyaman.github.io', base = '/kominka-techo/';
const id = 'kominka_techo', key = 'mina:consent:' + id + ':v1';
const sample = base + 'read/shoji-square/';
const marker = 'private-data-not-for-analytics';
const isCmd = obj => Object.prototype.toString.call(obj) === '[object Arguments]';
const expected = ['site_id', 'site_category', 'content_group', 'content_id', 'page_title', 'page_location', 'page_referrer', 'send_to'];
const only = v => JSON.parse(JSON.stringify(v));

function mock(params = {}) {
  const calls = [], nodes = {}, store = { [key]:'granted', ...params.store };
  function eventTarget() {
    const handlers = new Map();
    return {
      addEventListener(k, fn) { if (!handlers.has(k)) handlers.set(k, []); handlers.get(k).push(fn); },
      fire(k, event = {}) { for (const h of handlers.get(k) || []) h(event); }
    };
  }
  const loc = {origin, pathname: sample, search:'', hash:'', ...params.location};
  const doc = {
    ...eventTarget(), visibilityState: params.visibility || 'visible', prerendering: !!params.prerender,
    title:marker, referrer:marker,
    querySelector(q) {
      assert.match(q,/canonical/);
      if (params.canonical === null) return null;
      return {href:params.canonical || loc.origin + loc.pathname.replace(/index\.html$/, '')};
    },
    getElementById(k) { return k === params.missing ? null : nodes[k] ??= eventTarget(); },
    head: { appendChild(el) { calls.push(el); } },
    createElement(type) { assert.equal(type,'script'); return {}; }
  };
  const win = {...eventTarget(), ...params.window};
  win.self = win;
  win.top = params.frame ? {} : win;
  const localStorage = {
    getItem(k) { if(params.noRead) throw Error('no storage'); return store[k] ?? null; },
    setItem(k,v) { if(params.noWrite) throw Error('read-only'); store[k] = v; }
  };
  const context = vm.createContext({window:win, document:doc, navigator:params.nav || {}, URLSearchParams, location:loc, localStorage});
  const boot = () => program.runInContext(context);
  boot();
  const activity = (event, options = {}) => doc.fire('mina:activity', {detail:{
    site_id:id, event, page_location:marker, page_title:marker, page_referrer:marker, send_to:marker,
    query:marker, text:marker, form:marker, content_id:marker, ...options
  }});
  function choose(v) { const el = nodes['mina-consent']; el.checked = v; el.fire('change'); }
  const entries = () => win.dataLayer || [];
  const events = () => entries().filter(c => isCmd(c) && c[0] === 'event');
  return {boot,calls,store,doc,win,loc,nodes,choose,entries,activity,events};
}
function quiet(s,msg) {
  assert.equal(s.calls.length,0,msg);
  assert.equal(s.entries().length,0,msg);
}
function chatter(s) {
  s.win.fire('pageshow',{persisted:true}); s.win.fire('pageshow'); s.win.fire('storage');
  s.activity('page_view'); s.activity('page_view');
}
function checkSingle(s, row) {
  const where = row.url;
  assert.equal(s.calls.length,1,where);
  assert.equal(s.calls[0].src,'https://www.googletagmanager.com/gtm.js?id='+GTM);
  assert.equal(s.calls[0].referrerPolicy,'no-referrer');
  const [consent,set,init,pv]=s.entries();
  assert(isCmd(consent) && consent[0]==='consent' && consent[1]==='default');
  assert.equal(consent[2].analytics_storage,'granted');
  for(const k of ['ad_storage','ad_user_data','ad_personalization','personalization_storage']) assert.equal(consent[2][k],'denied');
  assert(isCmd(set) && set[0]==='set');
  for(const k of ['send_page_view','allow_google_signals','allow_ad_personalization_signals','url_passthrough']) assert.equal(set[1][k],false);
  assert.equal(set[1].ads_data_redaction,true);
  assert.equal(init.event,'gtm.js');
  assert(isCmd(pv),'expected arguments command, not a second object trigger on '+where);
  assert.equal(s.entries().length,4,where);
  assert.equal(pv[0],'event'); assert.equal(pv[1],'page_view'); assert.equal(pv.length,3);
  const relative=where.slice((origin+base).length).replace(/\/$/,'');
  const article=relative.startsWith('read/');
  const slug=article?relative.slice(5):relative.replaceAll('/','-')||'home';
  const meta={site_id:id,site_category:'lifestyle',page_location:where,page_title:row.title,
    page_referrer:'',content_id:slug,content_group:article?content.get(slug):slug,send_to:GA};
  assert.deepEqual(only(pv[2]),meta,where);
  for(const [k,v] of Object.entries(meta)) if(k!=='send_to') assert.equal(set[1][k],v);
}
function userEvents(s) {
  s.activity('page_view',{site_id:'other'});
  s.activity('bogus'); s.activity('share',{method:'cancelled'}); s.activity('search',{site_id:'other'});
  s.activity('share',{method:'native'}); s.activity('content_end');
  s.activity('search',{method:marker}); s.activity('share',{method:'copy_link'});
  assert.deepEqual(Array.from(s.events(),v=>v[1]), ['page_view','share','content_end','search','share']);
  assert.equal(s.entries().length,8);
  assert.deepEqual(Array.from(s.events(),v=>v[2].method), [undefined,'native',undefined,undefined,'copy_link']);
  for (const cmd of s.events()) {
    assert.equal(cmd.length,3);
    assert.deepEqual(Object.keys(cmd[2]).sort(),expected.concat(cmd[1]==='share'?['method']:[]).sort());
    for(const k of expected)assert.equal(cmd[2][k],s.events()[0][2][k]);
  }
  assert(!JSON.stringify(s.entries()).includes(marker));
  assert.deepEqual(Array.from(s.entries().filter(e=>!isCmd(e)),e=>e.event),['gtm.js']);
}
assert.equal(pages.length,80);
assert.equal(new Set(pages.map(p=>p.url)).size,pages.length);
assert.equal(content.size,66);
const registry = new Map(JSON.parse(code.match(/new Map\((\[.*?\])\);/s)[1]));
assert.deepEqual(Array.from(registry.keys()).sort(),pages.map(p=>new URL(p.url).pathname).sort());
for(const page of pages) {
  assert(page.url.startsWith(origin+base));
  const pathname=new URL(page.url).pathname;
  const html=read(pathname.slice(base.length)+'index.html');
  assert.equal((html.match(/src="\/kominka-techo\/mina-measure\.js"/g)||[]).length,1,page.url);
  for(const name of ['mina-privacy','mina-consent','mina-consent-status']) assert(html.includes('id="'+name+'"'),page.url);
  for(const suffix of ['','index.html']) {
    const s=mock({location:{pathname:pathname+suffix,hash:'#part1'}});
    s.boot(); chatter(s); checkSingle(s,page); userEvents(s);
  }
  for(const options of [{store:{[key]:undefined}},{store:{'mina:production':'1'}},{nav:{webdriver:true}},{location:{pathname,search:'?mina_no_track=1'}}]) {
    const s=mock({location:{pathname},...options});
    chatter(s); s.activity('search'); s.activity('share',{method:'native'}); quiet(s,page.url);
  }
}
for(const file of ['404.html','saved/index.html']) assert(!read(file).includes('mina-measure.js'));
const blocked = {
  frame:{frame:true}, wrongCanonical:{canonical:origin+base}, missingCanonical:{canonical:null}, missingUi:{missing:'mina-consent'},
  privateSite:{location:{origin:'https://kominka-techo.mossyelf3.chatgpt.site'}},localhost:{location:{origin:'http://localhost'}},
  utility:{location:{pathname:base+'saved/'}}, error:{location:{pathname:base+'404.html'}},other:{location:{pathname:'/kentaro-ballpark/'}},
  unknown:{location:{pathname:base+'read/unknown/'}}, prerender:{prerender:true},initialPrerender:{visibility:'prerender'},
  dnt:{nav:{doNotTrack:'1'}}, winDnt:{window:{doNotTrack:'1'}},gpc:{nav:{globalPrivacyControl:true}},
  gaDisabled:{window:{['ga-disable-'+GA]:true}}, windowOptOut:{window:{minaOptOut:true}},
  optOut:{store:{'mina:opt-out':'1'}},production:{store:{'mina:production':'true'}},denied:{store:{[key]:'denied'}},
  unreadable:{noRead:true}, query:{location:{search:'?q='+marker}}, optParam:{location:{search:'?mina_no_track=1'}},
  hash:{location:{hash:'#preview'}},debug:{location:{search:'?gtm_debug=x'}}
};
for(const [label, opts] of Object.entries(blocked)) {
  const s=mock(opts); chatter(s); s.activity('share',{method:'copy_link'}); s.activity('search'); quiet(s,label);
  if(label==='optParam') {assert.equal(s.store['mina:production'],'1');assert.equal(s.store[key],'denied');}
}
const row = pages.find(p=>p.url===origin+sample);
const change = mock({store:{[key]:undefined}});
quiet(change); change.choose(true); chatter(change); checkSingle(change,row);
change.choose(false); assert.equal(change.store[key],'denied'); assert.equal(change.win['ga-disable-'+GA],true);
change.activity('search'); change.choose(true); chatter(change);
assert.equal(change.entries().length,4); assert.equal(change.calls.length,1);
const noWrite=mock({store:{[key]:undefined},noWrite:true});noWrite.choose(true);quiet(noWrite);
const cross=mock(); cross.store['mina:opt-out']='1';cross.win.fire('storage');cross.activity('search');
assert.equal(cross.win['ga-disable-'+GA],true);assert.equal(cross.entries().length,4);
const loadFail=mock();loadFail.calls[0].onerror();chatter(loadFail);loadFail.activity('content_end');assert.equal(loadFail.entries().length,4);
const prerender=mock({prerender:true});quiet(prerender);prerender.doc.prerendering=false;prerender.doc.fire('prerenderingchange');checkSingle(prerender,row);
console.log('PASS offline VM: '+pages.length+' canonical + 80 index.html, 320 exclusion cases, '+Object.keys(blocked).length+' boundary cases, consent/storage transitions and failed loading. One targeted arguments page_view per consenting display. No external requests. GTM delivery and GA4 receipt are not simulated.');
