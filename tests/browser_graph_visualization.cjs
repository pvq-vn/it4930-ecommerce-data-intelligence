/* Optional localhost browser gate; Playwright is a test-only /tmp installation. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs/promises');
const path=require('node:path');
const output=path.resolve(process.env.MARKET_BROWSER_OUTPUT||'/tmp/graph-r2-browser');
const base=process.env.MARKET_TEST_URL||'http://127.0.0.1:8517';
const report={started:new Date().toISOString(),checks:[],errors:[],console:[],requests:[],timings:[],layouts:[]};
function check(message){report.checks.push(message);console.log(message);}
async function settled(page,changed=false){
 await page.getByTestId('stApp').waitFor({timeout:180000});
 if(changed)await page.waitForFunction(()=>document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state')==='running',null,{timeout:1500}).catch(()=>{});
 await page.waitForFunction(()=>document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state')==='notRunning',null,{timeout:180000});
 assert.equal(await page.getByTestId('stException').count(),0);
}
async function select(page,label,value){
 if(['Chế độ xem','Giới hạn sản phẩm minh họa'].includes(label))await openGraph(page);
 const input=page.getByRole('combobox',{name:label,exact:true});
 await input.focus();await input.press('ArrowDown');
 await page.getByRole('option',{name:value,exact:true}).click();await settled(page,true);
}
async function openGraph(page){
 const summary=page.locator('summary').filter({hasText:'05 — Cấu trúc thị trường'});
 if(!(await summary.evaluate(el=>el.parentElement.open)))await summary.click();
}
async function graph(page){
 await openGraph(page);
 const iframe=page.locator('iframe').first();await iframe.waitFor({timeout:60000});
 const frame=await (await iframe.elementHandle()).contentFrame();
 await frame.locator('#graph-app[data-ready="true"]').waitFor({timeout:30000});return frame;
}
async function payload(frame){return JSON.parse(await frame.locator('#graph-data').textContent());}
async function toggle(page){const control=page.getByRole('switch',{name:'Hiển thị đồ thị',exact:true});await control.focus();await control.press('Space');await settled(page,true);}
async function focusToggle(page){const c=page.getByRole('checkbox',{name:'Tập trung phân khúc đang chọn',exact:true});await c.focus();await c.press('Space');await settled(page,true);}
async function capture(page,name){await page.locator('iframe').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(output,name+'.png')});}
(async()=>{
 await fs.mkdir(output,{recursive:true});const browser=await chromium.launch({channel:'chrome',headless:true});
 const context=await browser.newContext({viewport:{width:1440,height:1000}});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();
 page.on('pageerror',e=>report.errors.push(e.message));page.on('console',e=>{if(['error','warning'].includes(e.type()))report.console.push({type:e.type(),text:e.text()});});
 page.on('requestfailed',r=>report.requests.push({url:r.url(),error:r.failure()?.errorText}));
 try{
  report.browser=browser.version();await page.goto(base);await settled(page);
  // Dismiss a framework tutorial if present, so screenshots show the application.
  const dismiss=page.getByRole('button',{name:"Don't show again",exact:true});if(await dismiss.count())await dismiss.click();
  await page.getByRole('tab',{name:'Cơ hội kinh doanh',exact:true}).click();
  await page.locator('summary').filter({hasText:'05 — Cấu trúc thị trường'}).click();
  assert.equal(await page.locator('iframe').count(),0);check('Lazy: no iframe while disabled');
  let start=Date.now();await toggle(page);let frame=await graph(page);report.timings.push({name:'first-open-app-rerun',ms:Date.now()-start});
  report.timings.push({name:'iframe-layout',...(await frame.locator('#graph-app').evaluate(()=>graphTiming))});
  let data=await payload(frame);assert.equal(data.context.requested_mode,'Priority Opportunity');assert.equal(data.context.focus,true);assert(data.sampling.visible_products<=30);assert(data.opportunity_edges.length>0);
  check('Priority focus with real proposals');report.snapshot=data.context.snapshot_id;
  const proposal=data.opportunity_edges[0];await frame.locator('#node-list').selectOption(proposal.to);
  await frame.locator('#detail').getByText('Đề xuất #'+proposal.candidate.rank,{exact:true}).waitFor();
  assert((await frame.locator('#detail').textContent()).includes(proposal.candidate.listing_record_id));
  assert.equal(await frame.locator('#mynetwork').evaluate(()=>network.getSelectedNodes().length),1);
  await page.locator('iframe').scrollIntoViewIfNeeded();
  await frame.waitForFunction(id=>{const p=network.getPositions([id])[id],v=network.getViewPosition();return Math.hypot(p.x-v.x,p.y-v.y)<1;},proposal.to);
  const position=await frame.locator('#mynetwork').evaluate((_el,id)=>network.canvasToDOM(network.getPositions([id])[id]),proposal.to);
  const canvasBox=await frame.locator('canvas').boundingBox();
  await page.mouse.move(canvasBox.x+position.x,canvasBox.y+position.y);
  await frame.locator('.vis-tooltip').waitFor({state:'visible',timeout:5000});
  assert((await frame.locator('.vis-tooltip').textContent()).includes(proposal.candidate.brand));
  const frameText=await frame.locator('body').innerText();
  assert(frameText.includes('Mức phù hợp'));
  assert(!['Gap Severity','trung vị','Fit / Evidence','Hot Market','actionable'].some(word=>frameText.includes(word)));
  await capture(page,'priority-desktop');check('Plain Vietnamese product/source panel without gap severity or peer median');
  const scale=await frame.locator('#mynetwork').evaluate(()=>network.getScale());await frame.locator('#zoom-in').click();
  assert((await frame.locator('#mynetwork').evaluate(()=>network.getScale()))>scale);
  await frame.locator('#reset').click();assert.equal(await frame.locator('#node-list').inputValue(),'');
  await frame.locator('#search').fill('no-result-xyz');assert((await frame.locator('#result-count').textContent()).includes('0 kết quả'));
  await frame.locator('#search').press('Escape');await frame.locator('#search').fill(proposal.candidate.canonical_product_id);await frame.locator('#search').press('Enter');
  assert.equal(await frame.locator('#node-list').inputValue(),proposal.to);check('Search ID, no result, Escape and zoom/reset');
  // Neighbor highlighting must include every observed neighbor of the selected product.
  const adjacent=await frame.locator('#mynetwork').evaluate((_element,id)=>network.getConnectedNodes(id),proposal.to);
  assert(data.observed_edges.filter(e=>e.to===proposal.to).every(e=>adjacent.includes(e.from)));
  await select(page,'Chế độ xem','Phân khúc được quan tâm');frame=await graph(page);data=await payload(frame);
  assert.equal(data.context.mode,'Market Hotspot');assert(data.market_rows.every(r=>r.is_hot));assert.equal(data.opportunity_edges.length,0);
  await select(page,'Chế độ xem','Khoảng trống danh mục');await focusToggle(page);frame=await graph(page);data=await payload(frame);
  assert.equal(data.context.mode,'Market Gap');assert(data.market_rows.some(r=>r.status==='low_interest'||r.status==='insufficient_evidence'));assert(data.sampling.visible_products<=75);
  check('Hotspot uses V2 hot flags; Gap retains non-actionable audit rows');await capture(page,'gap-exploration');
  await select(page,'Chế độ xem','Tổng quan thị trường');frame=await graph(page);data=await payload(frame);assert.equal(data.sampling.cap,100);
  await select(page,'Giới hạn sản phẩm minh họa','180');frame=await graph(page);data=await payload(frame);assert(data.sampling.visible_products<=180);
  check('Overview 100/180 display caps without changing scoring');
  // Select a non-priority market using the existing parent selector, never an iframe bridge.
  const primary=page.getByRole('combobox',{name:'Chọn cơ hội / phân khúc',exact:true});await primary.focus();await primary.press('ArrowDown');
  const cold=page.getByRole('option').filter({hasText:'chưa có cơ hội phù hợp bộ lọc'}).first();
  assert(await cold.count()>0,'Snapshot test must include a non-ready market for fallback verification');
  if(await cold.count()){await cold.click();await settled(page,true);await select(page,'Chế độ xem','Cơ hội ưu tiên');frame=await graph(page);data=await payload(frame);assert.equal(data.context.mode,'Market Overview');assert(data.context.fallback_reason);assert.equal(data.opportunity_edges.length,0);check('Priority fallback keeps selected non-ready community');await capture(page,'priority-fallback');}else await primary.press('Escape');
  await select(page,'Nhà bán lẻ mục tiêu','FPT');frame=await graph(page);data=await payload(frame);assert.equal(data.context.target,'FPT');
  await select(page,'Ngành hàng','Điện thoại');frame=await graph(page);data=await payload(frame);assert.equal(data.context.category,'smartphone');assert.equal(data.context.target,'FPT');
  check('Target/category context changes discard old evidence');
  for(const width of [320,390,768,1024,1440]){
   await page.setViewportSize({width,height:1000});await page.locator('iframe').scrollIntoViewIfNeeded();frame=await graph(page);
   const geometry=await frame.locator('#graph-app').evaluate(root=>{const r=root.getBoundingClientRect(),canvas=document.querySelector('#mynetwork').getBoundingClientRect();return{bodyWidth:document.body.scrollWidth,viewport:innerWidth,height:r.height,viewportHeight:innerHeight,canvas:{x:canvas.x,y:canvas.y,width:canvas.width,height:canvas.height,bottom:canvas.bottom}};});
   assert(geometry.bodyWidth<=geometry.viewport+1);assert(geometry.height<=geometry.viewportHeight+1);assert(geometry.canvas.width>100&&geometry.canvas.height>100);assert(geometry.canvas.bottom<=geometry.viewportHeight+1);
   report.layouts.push({width,...geometry});await capture(page,'graph-'+width);
  }
  check('320/390/768/1024/1440: canvas and controls stay inside iframe');
  await page.setViewportSize({width:1440,height:1000});
  await select(page,'Chế độ xem','Khoảng trống danh mục');
  if(await page.getByRole('checkbox',{name:'Tập trung phân khúc đang chọn',exact:true}).isChecked())await focusToggle(page);
  frame=await graph(page);data=await payload(frame);
  report.warmContext={mode:data.context.mode,target:data.context.target,category:data.context.category,focus:data.context.focus,cap:data.sampling.cap,products:data.sampling.visible_products};
  // Warm lifecycle measurements; these include Streamlit's whole-app rerun.
  for(let i=0;i<10;i++){await toggle(page);assert.equal(await page.locator('iframe').count(),0);start=Date.now();await toggle(page);const reopened=await graph(page);const reopenedData=await payload(reopened);assert.equal(reopenedData.context.focus,data.context.focus);assert.equal(reopenedData.context.requested_mode,data.context.requested_mode);assert.equal(await page.locator('iframe').count(),1);assert.equal(await reopened.locator('canvas').count(),1);report.timings.push({name:'warm-reopen-app-rerun',iteration:i,ms:Date.now()-start});console.log(`Warm reopen ${i+1}/10`);}
  check('20 toggle transitions: one live iframe, no stale context');
  assert.deepEqual(report.errors,[]);assert(!report.console.some(e=>e.type==='error'));assert.deepEqual(report.requests,[]);
  report.passed=true;console.log(JSON.stringify({passed:true,checks:report.checks,timings:report.timings},null,2));
 }catch(error){report.failure=error.stack;await page.screenshot({path:path.join(output,'failure.png')}).catch(()=>{});throw error;}
 finally{report.finished=new Date().toISOString();await fs.writeFile(path.join(output,'report.json'),JSON.stringify(report,null,2));await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
