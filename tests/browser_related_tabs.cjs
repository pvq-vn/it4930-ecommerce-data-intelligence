/* Optional TV6/fair-value browser regression; same Playwright setup as the TV4 runner. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs/promises');
const out=process.env.MARKET_BROWSER_OUTPUT||'docs/evaluation_demo/browser_validation';
const baseUrl=process.env.MARKET_TEST_URL||'http://127.0.0.1:8501';
(async()=>{
 await fs.mkdir(out,{recursive:true});
 const browser=await chromium.launch({channel:'chrome',headless:true});const report={checks:[],errors:[],passed:false};
 try {
  const page=await browser.newPage({viewport:{width:1440,height:1000}});
  page.on('pageerror',e=>report.errors.push(e.message));
  async function settled(changed=false){
   if(changed)await page.waitForFunction(()=>document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state')==='running',null,{timeout:2500}).catch(()=>{});
   await page.waitForFunction(()=>document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state')==='notRunning',null,{timeout:180000});
   assert.equal(await page.getByTestId('stException').count(),0);
  }
  await page.goto(baseUrl);
  await settled();
  assert.equal(await page.getByRole('tab').count(),6);
  assert((await page.getByRole('tab').allTextContents()).every(label=>!(/\bTV[1-8]\b/).test(label)));
  await page.getByRole('tab',{name:'Cơ hội kinh doanh',exact:true}).click();
  const theme=page.getByRole('switch',{name:/Chế độ tối/});
  report.themes=[];
  for(const dark of [false,true,false]){
   if(await theme.isChecked()!==dark){await theme.focus();await theme.press('Space');await settled(true);}
   const background=await page.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--ds-bg').trim());
   assert.equal(background,dark?'#0B1220':'#F8FAFC');
   for(const role of ['combobox','spinbutton']){
    const contrast=await page.getByRole(role).first().evaluate(input=>{
     const rgb=color=>color.match(/[\d.]+/g).map(Number);
     const luminance=color=>rgb(color).slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0);
     let parent=input,bg;
     do{bg=getComputedStyle(parent).backgroundColor;parent=parent.parentElement;}while(parent&&rgb(bg)[3]===0);
     const values=[luminance(getComputedStyle(input).color),luminance(bg)].sort((a,b)=>a-b);
     return (values[1]+.05)/(values[0]+.05);
    });
    assert(contrast>=4.5,`${role} contrast ${contrast.toFixed(2)} in ${dark?'dark':'light'} mode`);
   }
   assert.equal(await page.getByRole('button',{name:'Tải sản phẩm đề xuất (CSV)',exact:true}).count(),1);
   report.themes.push({dark,background});
   await page.screenshot({path:out+(dark?'/market-dark.png':'/market-light.png')});
  }
  report.checks.push('six business tabs and Light/Dark/Light market rendering');
  await page.getByRole('tab',{name:'Tiếng nói khách hàng',exact:true}).click({timeout:120000});await settled();
  const selector=page.getByRole('combobox',{name:'Chọn biểu đồ phân tích NLP chuyên sâu',exact:true});
  const initial=await selector.inputValue();await selector.click();
  if(await selector.getAttribute('aria-expanded')!=='true')await selector.press('ArrowDown');
  const options=await page.getByRole('option').allTextContents();
  console.log('NLP options',JSON.stringify(options));
  await page.getByRole('option').nth(1).click();await settled(true);
  assert.notEqual(await selector.inputValue(),initial);
  await selector.scrollIntoViewIfNeeded();await page.screenshot({path:out+'/tv6-chart.png'});report.checks.push('TV6 chart selector rerun');
  await page.getByRole('tab',{name:'Thẩm định giá hợp lý',exact:true}).click();
  await page.getByText('Giá niêm yết thực tế tại sàn',{exact:true}).waitFor();report.checks.push('fair value audited listing mode');
  const simulation=page.getByRole('radio',{name:'2. Mô phỏng định giá SKU mới có khóa tương thích phần cứng (B2B Category Manager)',exact:true});await simulation.focus();await simulation.press('Space');await settled(true);assert(await simulation.isChecked());
  await page.getByRole('button',{name:'Dự đoán giá',exact:true}).click();await settled(true);
  await page.getByText('Giá dự đoán',{exact:true}).waitFor();
  await page.getByText('Giá dự đoán',{exact:true}).scrollIntoViewIfNeeded();await page.screenshot({path:out+'/fair-value-simulation.png'});
  report.checks.push('compatible SKU simulation prediction and SHAP result');assert.deepEqual(report.errors,[]);report.passed=true;
  console.log(JSON.stringify(report,null,2));
 }catch(e){report.error=e.stack;console.error(e);process.exitCode=1}
 finally{await fs.writeFile(out+'/related-tabs-report.json',JSON.stringify(report,null,2));await browser.close()}
})();
