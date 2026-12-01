/* Isolated localhost benchmark. See graph_benchmark_app.py; no production hooks. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs/promises');
const path=require('node:path');
const out=process.env.MARKET_BROWSER_OUTPUT||'/tmp/graph-performance';
const base=process.env.MARKET_TEST_URL||'http://127.0.0.1:8533';
const probe=process.env.MARKET_BENCH_PROBE==='1';
const report={runs:[],filterRuns:[],errors:[],scope:'Graph open: graph caches cold/warm; V2/app already loaded. Includes server, transport and layout; excludes initial six-tab startup.'};
async function idle(page){
 await page.waitForFunction(()=>document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state')==='notRunning',null,{timeout:180000});
 assert.equal(await page.getByTestId('stException').count(),0);
}
async function change(page,action){
 // Observe before the input event, so a fast fragment run cannot be missed
 // and incorrectly charged a fixed waitForFunction timeout.
 await page.evaluate(()=>{
  const app=document.querySelector('[data-testid="stApp"]');
  window.benchmarkRun=new Promise((resolve,reject)=>{
   let started=false;
   const timer=setTimeout(()=>{observer.disconnect();reject(Error('No completed Streamlit run'));},180000);
   const observer=new MutationObserver(records=>{
    if(records.some(r=>r.oldValue==='running')||app.getAttribute('data-test-script-state')==='running')started=true;
    if(started&&app.getAttribute('data-test-script-state')==='notRunning'){observer.disconnect();clearTimeout(timer);resolve();}
   });
   observer.observe(app,{attributes:true,attributeFilter:['data-test-script-state'],attributeOldValue:true});
  });
 });
 const started=Date.now();await action();await page.evaluate(()=>window.benchmarkRun);await idle(page);return Date.now()-started;
}
async function toggle(page){const c=page.getByRole('switch',{name:'Hiển thị đồ thị',exact:true});return change(page,async()=>{await c.focus();await c.press('Space');});}
async function select(page,label,value){return change(page,async()=>{
 const c=page.getByRole('combobox',{name:label,exact:true});await c.focus();await c.press('ArrowDown');await page.getByRole('option',{name:value,exact:true}).click();
});}
async function frame(page){const handle=await page.locator('iframe').first().elementHandle();const f=await handle.contentFrame();await f.locator('#graph-app[data-ready="true"]').waitFor({timeout:30000});return f;}
async function count(page){return Number((await page.getByText(/^benchmark-full-runs=/).innerText()).split('=')[1]);}
(async()=>{
 await fs.mkdir(out,{recursive:true});const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
  const context=await browser.newContext({viewport:{width:1440,height:1000}});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();page.on('pageerror',e=>report.errors.push(e.message));
  report.browser=browser.version();await page.goto(base);await page.getByRole('tab',{name:'Cơ hội kinh doanh',exact:true}).click({timeout:180000});await idle(page);
  const summary=page.locator('summary').filter({hasText:'05 — Cấu trúc thị trường'});await summary.click();
  // Filter baseline with graph off, priming both cached contexts first.
  for(let i=0;i<(probe?2:12);i++){const ms=await select(page,'Số mẫu máy đề xuất',i%2?'5':'3');if(i>=2)report.filterRuns.push(ms);}
  if(process.env.MARKET_BENCH_FILTER_ONLY==='1'){report.completed=true;return;}
  await toggle(page);await frame(page);
  const cases=[['Cơ hội ưu tiên',30,true],['Khoảng trống danh mục',75,false],['Tổng quan thị trường',100,false],['Tổng quan thị trường',180,false]];
  for(const [mode,cap,focus] of (probe?cases.slice(0,1):cases)){
   const modeInput=page.getByRole('combobox',{name:'Chế độ xem',exact:true});
   if(await modeInput.inputValue()!==mode)await select(page,'Chế độ xem',mode);
   const check=page.getByRole('checkbox',{name:'Tập trung phân khúc đang chọn',exact:true});
   if(await check.isChecked()!==focus)await change(page,async()=>{await check.focus();await check.press('Space');});
   const budget=page.getByRole('combobox',{name:'Giới hạn sản phẩm minh họa',exact:true});
   if(await budget.inputValue()!==String(cap))await select(page,'Giới hạn sản phẩm minh họa',String(cap));
   await frame(page);await toggle(page);
   for(const [kind,n] of (probe?[['cold',1],['warm',3]]:[['cold',3],['warm',10]]))for(let i=0;i<n;i++){
    if(kind==='cold')await change(page,()=>page.getByRole('button',{name:'Clear Graph caches (benchmark only)',exact:true}).click());
    const parent=await count(page),start=Date.now();await toggle(page);const f=await frame(page),ms=Date.now()-start;
    const data=JSON.parse(await f.locator('#graph-data').textContent());
    const interaction=await f.evaluate(()=>{
     const start=performance.now();document.getElementById('search').value='no-result-benchmark';document.getElementById('search').dispatchEvent(new Event('input'));
     const searchMs=performance.now()-start;const clicked=performance.now();document.getElementById('zoom-in').click();return {searchMs,clickMs:performance.now()-clicked};
    });
    report.runs.push({kind,mode,cap,iteration:i,ms,parentReruns:(await count(page))-parent,products:data.sampling.visible_products,snapshot:data.context.snapshot_id,provenance:data.provenance,layout:await f.evaluate(()=>graphTiming),...interaction});
    await toggle(page);
   }
   // Leave graph on for the next mode's controls.
   await toggle(page);await frame(page);console.log(`${mode} cap${cap}: ${probe?'probe':'3 cold / 10 warm'} complete`);
  }
  assert.deepEqual(report.errors,[]);
  report.fragmentIsolated=report.runs.every(r=>r.parentReruns===0);
  if(process.env.EXPECT_GRAPH_FRAGMENT==='1')assert(report.fragmentIsolated,'Graph interaction reran the parent six-tab app');
  report.budgetsPassed=report.runs.every(r=>r.ms<=(r.kind==='cold'?3000:1000)&&r.searchMs<=100&&r.clickMs<=100);
  report.completed=true;
 }finally{await fs.writeFile(path.join(out,'report.json'),JSON.stringify(report,null,2));await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
