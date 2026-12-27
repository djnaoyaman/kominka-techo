'use strict';
(() => {
 const one=s=>document.querySelector(s);
 const link=one('link[rel=canonical]')?.href;
 const message=one('#toast');
 let timer;
 function notify(text) {
  clearTimeout(timer);
  message.textContent=text;
  message.classList.add('shown');
  timer=setTimeout(()=>message.classList.remove('shown'),2300);
 }
 function event(name,method) {
  document.dispatchEvent(new CustomEvent('mina:activity',{detail:{site_id:'kominka_techo',event:name,method}}));
 }
 function manual(){
  const dialog=one('#copy-url'), field=one('#plain-link');
  field.value=link;
  if(!dialog.open)dialog.showModal();
  field.focus();field.select();
 }
 async function share(native){
  if (!link) return;
  const data={url:link,title:document.title};
  if(native&&navigator.share){
   try{await navigator.share(data);event('share','native');return}
   catch(e){if(e.name==='AbortError')return}
  }
  try{await navigator.clipboard.writeText(link);notify('リンクをコピーしました');event('share','copy_link')}
  catch{manual()}
 }
 document.querySelectorAll('[data-canonical]').forEach(button=>{
  if(!link){button.hidden=true;return}
  if(button.dataset.canonical==='native'&&!navigator.share){
   if(button.closest('.edition-tools')){button.hidden=true;return}
   button.textContent='リンクをコピー';
  }
  button.addEventListener('click',()=>share(button.dataset.canonical==='native'));
 });
 const target=one('.story #part2');
 if(target&&'IntersectionObserver' in window){
  const obs=new IntersectionObserver(records=>{if(records.some(r=>r.isIntersecting)){event('content_end');obs.disconnect()}});
  obs.observe(target.querySelector('p')||target);
 }
 for(const el of document.querySelectorAll('input[type=search]')) {
  let queryTimer;
  el.addEventListener('input',()=>{clearTimeout(queryTimer);if(el.value.trim())queryTimer=setTimeout(()=>event('search'),950)});
 }
 document.querySelectorAll('button[data-word]').forEach(b=>b.addEventListener('click',()=>event('search')));
 let install=null;
 window.addEventListener('beforeinstallprompt',ev=>{
  ev.preventDefault();install=ev;one('#install-device').hidden=false;
 });
 one('#install-device')?.addEventListener('click',async()=>{
  if(install){await install.prompt();install=null;one('#install-device').hidden=true}
 });
})();
