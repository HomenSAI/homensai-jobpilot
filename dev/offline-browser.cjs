// HomenS.AI JobPilot | PolyForm Noncommercial 1.0.0 | Serhii Khomenko
const {chromium}=require('playwright'), fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url'), assert=require('node:assert/strict');
(async()=>{
 const suite=process.argv[2];
 if(!suite){
  for(const name of ['guide','languages','statistics','versions']){
   require('node:child_process').execFileSync(process.execPath,[__filename,name],{stdio:'inherit',timeout:90000});
  }
  return;
 }
 assert(['guide','languages','statistics','versions'].includes(suite));
 const b=await chromium.launch({channel:process.env.JP_BROWSER||'msedge',headless:true,args:['--disable-background-networking']});
 const dir=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'jp-test-'));
 try{
 const c=await b.newContext({offline:true,serviceWorkers:'block'}),p=await c.newPage();
 p.setDefaultTimeout(3000);
 const errors=[],net=[];
 const local=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Berlin',hour:'2-digit',minute:'2-digit'});
 assert.deepEqual(['2026-03-29T00:30Z','2026-03-29T01:30Z','2026-10-25T00:30Z','2026-10-25T01:30Z'].map(t=>local.format(new Date(t))),['01:30','03:30','02:30','02:30']);
 p.on('pageerror',e=>errors.push(e.message));
 p.on('request',r=>{if(/^https?:/.test(r.url()))net.push(r.url())});
 await c.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{if(window.deny)throw Error();window.copied=t}}}));
 const open=(f,q='')=>p.goto(pathToFileURL(path.resolve(f)).href+q);
 const visible=s=>p.locator(s).isVisible(),text=s=>p.locator(s).innerText();
 if(suite==='versions'){
  const files=require('node:child_process').execFileSync('git',['ls-files','-z','*.html'],{encoding:'utf8'}).split('\0').filter(Boolean);
  const version='v'+fs.readFileSync('VERSION','utf8').trim();
  for(const file of files){
   await open(file);
   for(const width of [360,1536]){
    await p.setViewportSize({width,height:800});
    const result=await p.evaluate(expected=>{
     const badges=document.querySelectorAll('[data-app-version]');
     if(badges.length!==1)return 'count '+badges.length;
     const badge=badges[0];
     document.documentElement.style.scrollBehavior='auto';
     for(const y of [0,document.documentElement.scrollHeight]){
      scrollTo(0,y);
      const rect=badge.getBoundingClientRect();
      if(badge.textContent.trim()!==expected || rect.left!==0 || Math.abs(rect.bottom-innerHeight)>1 ||
         rect.width<35 || rect.height<12 || getComputedStyle(badge).visibility!=='visible')
        return [badge.textContent,rect.left,rect.bottom,rect.width,rect.height];
     }
     return true;
    },version);
    assert.equal(result,true,file+' '+width+' '+JSON.stringify(result));
   }
  }
  console.log(version,files.length,'pages, two widths, top and bottom PASS');
 }
 if(suite==='guide'){
 for(const w of [360,1280]){
  await p.setViewportSize({width:w,height:820});
  await open('index.html','#ru');await p.click('.jp-start');
  await p.waitForURL('**/prompts.html');
  for(const item of await p.locator('article,details').all()){
   if(await item.locator('summary').count())await item.locator('summary').click();
   await item.locator('button').focus();await p.keyboard.press('Enter');
   assert.equal(await p.evaluate(()=>window.copied),await item.locator('pre').textContent());
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  await p.evaluate(()=>window.deny=true);await p.click('article button');
  assert.equal(await p.evaluate(()=>getSelection().toString()),await text('article pre'));
  console.log('prompts',w,await p.locator('button').count(),'copied + fallback');
 }
 for(const lang of ['en','ru','de','uk']){
  const base=lang==='en'?'.':'docs/'+lang;
  for(const name of fs.readdirSync(base).filter(x=>x.endsWith('.html'))){
   await open(path.join(base,name));assert(await visible('main'),name);
  }
  const template=fs.readFileSync('dashboard_template/readiness.html','utf8');
  const ready=path.join(dir,lang+'.html');
  fs.writeFileSync(ready,template.replace('<html lang="en">','<html lang="'+lang+'">').replaceAll('{{STATUS_COLOR}}','red').replaceAll('{{READY_LABEL}}','90%').replaceAll('{{READY_PERCENT}}','90').replaceAll('{{DONE_COUNT}}','9').replaceAll('{{REQUIRED_COUNT}}','10'));
  await open(ready);assert(await visible('#sys-h .l-'+lang));
  assert.equal(await p.locator('#sys-h span:visible').count(),1);
  assert(await visible('.s-red'));assert(!await visible('.s-green'));
  assert.match(await text('.gauge-caption'),/90/);
  assert.equal(await p.locator('script').count(),0);
 }
 console.log('HTML editions + readiness headings OK');
 await open('docs/ru/overview_author.html');
 for(const width of [320,360,768,1280,1281,1366,1536,1920]){
  await p.setViewportSize({width,height:820});
  assert(await visible('.jp-start'));
  assert(await p.evaluate(()=>{
   const bar=document.querySelector('.topbar .wrap'),nav=bar.querySelector('nav');
   return bar.scrollWidth<=bar.clientWidth+1 && nav.scrollWidth<=nav.clientWidth+1 &&
     (!nav.clientWidth||new Set(Array.from(nav.children,e=>e.offsetTop)).size===1);
  }),String(width));
 }
 await p.click('.jp-start');await p.waitForURL('**/prompts.html');
 await open('docs/ru/prompts.html','#gmail');
 await p.locator('#gmail pre').waitFor({state:'visible'});assert.match(await text('#gmail pre'),/08:00 до 15:00/);
 console.log('Rocket and weekday prompt PASS');
 }
 const dash='dashboard_template/index.html';
 if(suite==='languages'){
 for(const lang of ['en','de','uk','ru']){
  const base=lang==='en'?'':'docs/'+lang+'/';
  await open(base+'overview_author.html');
  await p.click('.jp-start');await p.waitForURL('**/prompts.html');
  assert.equal(await p.getAttribute('html','lang'),lang);
  assert.equal(await p.locator('pre').count(),24);
  const checked=await p.evaluate(async()=>{
   let count=0;
   for(const item of document.querySelectorAll('article,details')){
    if(item.matches('details'))item.open=true;
    const button=item.querySelector('button');
    if(!button.getClientRects().length)throw Error('Hidden button');
    window.copied=null;
    button.click();await Promise.resolve();
    if(window.copied!==item.querySelector('pre').textContent)throw Error('Copy mismatch');
    count++;
   }
   return count;
  });
  assert.equal(checked,24);
  await open(base+'prompts.html','#interview');
  await p.locator('#interview pre').waitFor({state:'visible'});
  await p.locator('nav a[lang="de"]').click();
  await p.locator('#interview pre').waitFor({state:'visible'});
  assert.equal(await p.getAttribute('html','lang'),'de');
  await open(base+'prompts.html','#gmail');
  await p.locator('nav a[lang="ru"]').click();
  await p.locator('#gmail pre').waitFor({state:'visible'});
  assert.equal(await p.getAttribute('html','lang'),'ru');
 }
 console.log('96 prompts and language switching PASS');
 await open('index.html');
 for(const lang of ['ru','uk','de','en']){
  await p.click('.langs a[lang="'+lang+'"]');
  await p.locator('.jp-start[lang="'+lang+'"]').waitFor();
  assert.equal(await p.getAttribute('.jp-start','href'),(lang==='en'?'':'docs/'+lang+'/')+'prompts.html');
 }
 await open(dash);
 for(const lang of ['ru','uk','de','en']){
  await p.click('[data-lang="'+lang+'"]');
  const target=(lang==='en'?'../':'../docs/'+lang+'/')+'prompts.html';
  assert.equal(await p.getAttribute('.jp-start','href'),target);
  for(const width of [320,360,375,465,690,1280,1281,1441,1536,1601,1920]){
   await p.setViewportSize({width,height:820});
   assert(await p.evaluate(()=>{
    const bar=document.querySelector('.topbar .wrap'),nav=bar.querySelector('nav');
    return bar.scrollWidth<=bar.clientWidth+1 && nav.scrollWidth<=nav.clientWidth+1 &&
      bar.getBoundingClientRect().top===0 && bar.offsetHeight<=72;
   }),lang+' '+width);
  }
 }
 console.log('Index, dashboard languages and header sizes PASS');
 }
 if(suite==='statistics'){
 for(const lang of ['ru','uk','de','en']){
  await open(dash,'?lang='+lang);assert.equal(await p.getAttribute('html','lang'),lang);
  assert(!await visible('#err'));assert.match(await text('#count'),/36/);
 }
 console.log('4 locales',await text('#count'));
 const rowIds=()=>p.locator('#out tr[data-id]').evaluateAll(rs=>rs.map(r=>r.dataset.id));
 const chronological=async sign=>{
  const ts=await p.evaluate(()=>Object.fromEntries(window.JP_DATA.applications.map(a=>[a.id,Date.parse(a.sent_at||a.status_at||a.planned_at)])));
  const dates=(await rowIds()).map(id=>ts[id]).filter(Number.isFinite);
  assert.equal(dates.length,36);
  assert.deepEqual(dates,[...dates].sort((a,b)=>sign*(a-b)));
 };
 await chronological(-1);
 const initial=await text('#out');
 await p.selectOption('#f-year','2025');assert.notEqual(await text('#out'),initial);
 await p.selectOption('#f-month','2025-12');await p.click('#reset');
 await p.selectOption('#f-sort','old');assert.notEqual(await text('#out'),initial);
 await chronological(1);
 const chips=await p.locator('#f-group button').all();assert.equal(chips.length,6);
 const groups=[];
 for(const chip of chips){
  await chip.click();const ids=await rowIds();groups.push(new Set(ids));
  assert.equal(Number((await text('#count')).match(/\d+/)[0]),ids.length);
 }
 assert.equal(groups.slice(1).reduce((n,g)=>n+g.size,0),36);
 await chips[0].click();
 for(const [sort,order] of [['pos',[1,2,3,4,5]],['rej',[4,3,2,1,5]]]){
  await p.selectOption('#f-sort',sort);
  const ranks=(await rowIds()).map(id=>order.findIndex(g=>groups[g].has(id)));
  assert.deepEqual(ranks,[...ranks].sort((a,b)=>a-b));
 }
 await p.fill('#f-search','Muster Maschinenbau');assert((await rowIds()).length>0);
 await p.click('#reset');await p.fill('#f-search','NO_SUCH_COMPANY');assert.match(await text('#count'),/\b0\b/);
 await p.click('#reset');await p.click('#expand');await p.click('#collapse');
 await p.setViewportSize({width:360,height:800});
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await p.emulateMedia({media:'print'});assert((await p.pdf()).length>1000);await p.emulateMedia({media:'screen'});
 const data=await p.evaluate(()=>window.JP_DATA);
 await p.click('#clear-sample');await p.reload();assert.match(await text('#count'),/\b0\b/);
 assert(!await visible('#clear-sample'));assert.equal((await rowIds()).length,0);

 for(const [name,mutate] of Object.entries({
  missing:null,syntax:'window.JP_DATA={',schema:d=>d.schema_version='99',
  status:d=>d.applications[0].status='unknown-test',quota:d=>d.quota.limit=-1,
  future:d=>d.generated_at='2026-02-31T12:00:00Z',dup:d=>d.applications.push(d.applications[0]),
  scope:d=>d.applications[0].person_id='other',reply:d=>d.responses[0].application_id='not-found',
  repeat:d=>d.responses.push(d.responses[0]),foreign:d=>d.responses[0].profile_id='other',
  literal:d=>d.applications[0].company='<b>Literal</b>',real:d=>d.demo=false
 })){
  const sub=path.join(dir,name,'dashboard_template');fs.mkdirSync(sub,{recursive:true});
  const file=path.join(sub,'index.html'),summary=path.join(sub,'summary.js');
  fs.copyFileSync(dash,file);
  const d=structuredClone(data);if(typeof mutate==='function')mutate(d);
  if(mutate)fs.writeFileSync(summary,typeof mutate==='string'?mutate:'window.JP_DATA='+JSON.stringify(d));
  await open(file,'?case='+name);
  const code={scope:'FIELD-profile_id',reply:'RESP#1-app',repeat:'-dup',foreign:'RESP#1-scope',missing:'FILE-missing',syntax:'FILE-empty',schema:'SCHEMA',status:'APP#1-status',quota:'QUOTA-limit',future:'FIELD-generated_at',dup:'-dup'}[name];
  if(code)assert((await text('#err')).includes(code),name);
  if(name==='literal'){assert((await p.textContent('#out')).includes('<b>Literal</b>'));assert.equal(await p.locator('#out .co b').count(),0)}
  else if(name==='real'){assert(!await visible('#clear-sample'));assert.match(await text('#count'),/36/)}
  else assert(await visible('#err'),name);
  if(name==='syntax')errors.splice(0,errors.length,...errors.filter(e=>!e.includes('Unexpected end')));
  console.log(name,'OK');
 }
 for(const folder of ['other',data.profile_id]){
  const sub=path.join(dir,'Local_Data/dashboard/profiles',folder);fs.mkdirSync(sub,{recursive:true});
  const file=path.join(sub,'index.html');fs.copyFileSync(dash,file);
  const d=structuredClone(data);d.demo=false;d.archive.folder_href='../../../../Local_Data/Archive/';
  fs.writeFileSync(path.join(sub,'summary.js'),'window.JP_DATA='+JSON.stringify(d));
  await open(file);
  if(folder==='other')assert((await text('#err')).includes('FIELD-profile_id'));
  else assert.match(await text('#count'),/36/);
 }
 }
 assert.deepEqual(errors,[]);assert.deepEqual(net,[]);
 }finally{await b.close();console.log('Edge closed');await fs.promises.rm(dir,{recursive:true,force:true,maxRetries:3})}
})().then(()=>console.log('PASS offline'),e=>{console.error(e);process.exitCode=1});
