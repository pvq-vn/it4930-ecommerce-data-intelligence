/* Optional real-browser verification. See src/evaluation_demo/README.md for setup. */
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { chromium } = require('playwright');

const baseUrl = process.env.MARKET_TEST_URL || 'http://127.0.0.1:8501';
const output = path.resolve(process.env.MARKET_BROWSER_OUTPUT || 'docs/evaluation_demo/browser_validation');
const marketName = 'Cơ hội kinh doanh';
const report = { started: new Date().toISOString(), checks: [], layouts: [], graphs: [], console: [], networkFailures: [], blockedExternal: [] };

async function settled(page, changed = false) {
  if (changed) {
    await page.waitForFunction(() => document.querySelector('[data-testid="stApp"]')?.getAttribute('data-test-script-state') === 'running', null, { timeout: 2500 }).catch(() => {});
  }
  await page.waitForFunction(() => {
    const app = document.querySelector('[data-testid="stApp"]');
    return app && app.getAttribute('data-test-script-state') !== 'running';
  }, null, { timeout: 180000 });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  assert.equal(await page.getByTestId('stException').count(), 0);
}

async function select(page, name, value) {
  const input = page.getByRole('combobox', { name, exact: true });
  await input.click();
  if (await input.getAttribute('aria-expanded') !== 'true') await input.press('ArrowDown');
  await page.getByRole('option', { name: value, exact: true }).click();
  await settled(page, true);
}

async function screenshot(page, name, anchor) {
  if (anchor) await anchor.scrollIntoViewIfNeeded();
  await page.screenshot({ path: path.join(output, `${name}.png`) });
}

async function download(page, name) {
  const pending = page.waitForEvent('download');
  await page.getByRole('button', { name: 'Tải sản phẩm đề xuất (CSV)', exact: true }).click();
  const file = await pending;
  assert.equal(file.suggestedFilename(), 'san_pham_de_xuat.csv');
  await file.saveAs(path.join(output, name));
}

async function graphInteractions(page, category, label) {
  console.log(`Checking PyVis ${category}`);
  const summary = page.locator('summary').filter({ hasText: `05 — Cấu trúc thị trường · Nhà bán lẻ – Sản phẩm chuẩn (${label})` });
  await summary.click();
  const graphToggle = page.getByRole('switch', { name: 'Hiển thị đồ thị', exact: true });
  if (!(await graphToggle.isChecked())) {
    await graphToggle.focus();
    await graphToggle.press('Space');
    await settled(page, true);
  }
  const iframe = page.locator('iframe').first();
  await iframe.waitFor({ timeout: 30000 });
  await iframe.scrollIntoViewIfNeeded();
  const graph = await (await iframe.elementHandle()).contentFrame();
  await graph.locator('canvas').waitFor({ timeout: 30000 });
  await graph.locator('body').evaluate(() => document.fonts.ready);
  await graph.locator('body').evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  const initial = await graph.locator('body').evaluate(() => ({ scale: network.getScale(), nodes: nodes.length, edges: edges.length, scripts: [...document.scripts].filter(s => s.src).map(s => s.src) }));
  assert(initial.nodes > 0 && initial.edges > 0);
  assert.deepEqual(initial.scripts, []);
  // Wait for the generated loading overlay instead of mutating physics in JavaScript.
  await graph.locator('#loadingBar').waitFor({ state: 'hidden', timeout: 30000 }).catch(async () => {
    assert.equal(await graph.locator('#loadingBar').count(), 0);
  });
  const canvas = graph.locator('canvas');
  await canvas.scrollIntoViewIfNeeded();
  const box = await canvas.boundingBox();
  const frameBox = await iframe.boundingBox();
  const viewport = page.viewportSize();
  assert(box && box.width > 100 && box.height > 100);
  const visible = {
    left: Math.max(0, box.x, frameBox.x), top: Math.max(0, box.y, frameBox.y),
    right: Math.min(viewport.width, box.x + box.width, frameBox.x + frameBox.width),
    bottom: Math.min(viewport.height, box.y + box.height, frameBox.y + frameBox.height),
  };
  assert(visible.right > visible.left && visible.bottom > visible.top);
  await screenshot(page, `pyvis-${category}-before`);
  await page.mouse.move((visible.left + visible.right) / 2, (visible.top + visible.bottom) / 2);
  const scaleBefore = await graph.locator('body').evaluate(() => network.getScale());
  await page.mouse.wheel(0, -300);
  await graph.waitForFunction(before => Math.abs(network.getScale() - before) > 1e-5, scaleBefore, { timeout: 10000 });
  const scaleAfter = await graph.locator('body').evaluate(() => network.getScale());
  assert(Math.abs(scaleAfter - scaleBefore) > 1e-5, `${category}: mouse wheel did not zoom graph`);
  const background = await graph.locator('body').evaluate((_body, bounds) => {
    for (let y = bounds.top; y < bounds.bottom - 50; y += 25) {
      for (let x = bounds.left; x < bounds.right - 80; x += 25) {
        if (!network.getNodeAt({ x, y })) return { x, y, position: network.getViewPosition() };
      }
    }
    return null;
  }, { left: visible.left - box.x + 15, right: visible.right - box.x,
       top: visible.top - box.y + 15, bottom: visible.bottom - box.y });
  assert(background);
  await page.mouse.move(box.x + background.x, box.y + background.y);
  await page.mouse.down();
  await page.mouse.move(box.x + background.x + 70, box.y + background.y + 45, { steps: 12 });
  await page.mouse.up();
  const panAfter = await graph.locator('body').evaluate(() => network.getViewPosition());
  assert(Math.hypot(panAfter.x - background.position.x, panAfter.y - background.position.y) > 1);
  await screenshot(page, `pyvis-${category}`);
  report.graphs.push({ category, ...initial, scaleBefore, scaleAfter, panBefore: background.position, panAfter });
  console.log(`Passed PyVis ${category}`);
  await summary.click();
}

(async () => {
  await fs.mkdir(output, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  let page;
  try {
    report.browser = browser.version();
    report.playwright = require('playwright/package.json').version;
    const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, acceptDownloads: true });
    // Localhost remains live; graphs must work even when public CDNs are unavailable.
    await context.route('**/*', route => {
      const url = new URL(route.request().url());
      if (['127.0.0.1', 'localhost'].includes(url.hostname) || ['data:', 'blob:'].includes(url.protocol)) return route.continue();
      report.blockedExternal.push(route.request().url());
      return route.abort();
    });
    page = await context.newPage();
    page.on('console', message => {
      if (['warning', 'error'].includes(message.type())) report.console.push({ type: message.type(), text: message.text() });
    });
    page.on('pageerror', error => report.console.push({ type: 'pageerror', text: error.message }));
    page.on('requestfailed', request => report.networkFailures.push({ url: request.url(), error: request.failure()?.errorText }));
    page.on('response', response => { if (response.status() >= 400) report.networkFailures.push({ url: response.url(), status: response.status() }); });
    await page.goto(baseUrl, { waitUntil: 'domcontentloaded' });
    await page.getByRole('tab', { name: marketName, exact: true }).click({ timeout: 120000 });
    await page.getByRole('button', { name: 'Tải sản phẩm đề xuất (CSV)', exact: true }).waitFor({ timeout: 120000 });
    await settled(page);
    const market = page.getByRole('tabpanel').filter({ has: page.getByRole('heading', { name: 'Cơ hội kinh doanh', exact: true }) });
    assert.equal(await page.getByRole('tab').count(), 6);
    assert.equal(await market.getByRole('combobox', { name: /model|cấu hình để tham khảo giá/i }).count(), 0);
    await download(page, 'viettel-laptop.csv');
    assert(!(await market.innerText()).includes('Giá đề xuất'));
    assert(!(await market.innerText()).includes('Gap Severity'));
    assert((await market.innerText()).includes('Phân khúc được quan tâm'));
    report.checks.push('six tabs; observed product prices without model pricing; real CSV download');

    for (const width of [1440, 1024, 768, 390, 320]) {
      await page.setViewportSize({ width, height: 1000 });
      await page.evaluate(() => document.fonts.ready);
      await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
      const layout = await page.getByTestId('stMain').evaluate(el => ({ client: el.clientWidth, scroll: el.scrollWidth, document: document.documentElement.scrollWidth }));
      assert(layout.scroll <= layout.client + 1, `Page overflow at ${width}px`);
      report.layouts.push({ width, ...layout });
      await screenshot(page, `top-${width}`, market.getByRole('heading', { name: 'Cơ hội kinh doanh', exact: true }));
      await screenshot(page, `products-${width}`, market.getByRole('heading', { name: '02 — Sản phẩm đề xuất', exact: true }));
    }
    report.checks.push('responsive 320/390/768/1024/1440px with no page-level horizontal overflow');
    await page.setViewportSize({ width: 1440, height: 1000 });

    const circles = market.getByTestId('stVegaLiteChart').first().locator('.mark-symbol path');
    await circles.first().scrollIntoViewIfNeeded();
    await circles.first().hover({ force: true });
    const tooltip = page.locator('#vg-tooltip-element');
    await tooltip.waitFor({ state: 'visible', timeout: 10000 });
    assert((await tooltip.innerText()).includes('Phân khúc'));
    await screenshot(page, 'opportunity-tooltip');
    const detail = page.locator('summary').filter({ hasText: '04 — Phân tích chi tiết phân khúc' });
    await detail.click();
    assert(await market.getByTestId('stVegaLiteChart').count() >= 3);
    assert(!(await market.innerText()).includes('Trung vị đối thủ'));
    await screenshot(page, 'segment-details', detail);
    await detail.click();
    report.checks.push('plain-language opportunity tooltip; detail heatmap/scatter; expand/collapse');

    await graphInteractions(page, 'laptop', 'Laptop');
    await select(page, 'Nhà bán lẻ mục tiêu', 'FPT');
    await download(page, 'fpt-laptop.csv');
    await select(page, 'Ngành hàng', 'Điện thoại');
    await select(page, 'Số mẫu máy đề xuất', '3');
    await download(page, 'fpt-smartphone.csv');
    await graphInteractions(page, 'smartphone', 'Điện thoại');
    await page.setViewportSize({ width: 390, height: 1000 });
    await graphInteractions(page, 'smartphone-mobile', 'Điện thoại');
    await page.setViewportSize({ width: 1440, height: 1000 });
    await select(page, 'Loại cơ hội', 'Phân khúc được quan tâm');
    await download(page, 'fpt-smartphone-hot.csv');
    report.checks.push('retailer/category/type/Top K reruns; Laptop and Smartphone PyVis mouse zoom and pan');

    const minimum = page.getByRole('spinbutton', { name: 'Giá từ (triệu đồng)', exact: true });
    const maximum = page.getByRole('spinbutton', { name: 'Giá đến (triệu đồng; 0 = không giới hạn)', exact: true });
    await minimum.fill('20'); await minimum.press('Enter'); await settled(page, true);
    await maximum.fill('10'); await maximum.press('Enter'); await settled(page, true);
    await page.getByText('Giá từ cần nhỏ hơn hoặc bằng giá đến.', { exact: true }).waitFor();
    assert.equal(await market.getByRole('button', { name: 'Tải sản phẩm đề xuất (CSV)', exact: true }).count(), 0);
    await minimum.fill('0'); await minimum.press('Enter'); await settled(page, true);
    await maximum.fill('0.1'); await maximum.press('Enter'); await settled(page, true);
    await page.getByText('Chưa có cơ hội đủ bằng chứng với bộ lọc này.', { exact: false }).waitFor();
    await maximum.fill('0'); await maximum.press('Enter'); await settled(page, true);
    report.checks.push('invalid and empty budgets; no stale products/download; reset budget');

    // Exercise tab navigation with real keyboard events, including off-screen labels.
    for (let index = 0; index < 6; index++) {
      const tab = page.getByRole('tab').nth(index);
      await tab.focus();
      await page.keyboard.press('Enter');
      assert.equal(await tab.getAttribute('aria-selected'), 'true');
    }
    await page.getByRole('tab', { name: marketName, exact: true }).focus();
    await page.keyboard.press('Enter');
    await page.getByRole('combobox', { name: 'Nhà bán lẻ mục tiêu', exact: true }).focus();
    await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').getAttribute('aria-label'), 'Ngành hàng');
    report.checks.push('keyboard access to all six tabs and filter focus order');

    const appErrors = report.console.filter(item => ['error', 'pageerror'].includes(item.type) || item.text.startsWith('WARN '));
    assert.deepEqual(appErrors, [], 'Application console errors or chart warnings');
    assert.deepEqual(report.networkFailures, [], 'Network failures');
    assert.deepEqual(report.blockedExternal, [], 'Unexpected external asset dependency');
    report.passed = true;
    console.log(JSON.stringify({ passed: true, checks: report.checks, layouts: report.layouts, graphs: report.graphs, frameworkWarnings: report.console }, null, 2));
  } catch (error) {
    report.passed = false; report.error = error.stack; console.error(error);
    if (page) {
      await page.screenshot({ path: path.join(output, 'failure.png') }).catch(() => {});
      await fs.writeFile('/tmp/market-browser-tests/failure.html', await page.content()).catch(() => {});
    }
    process.exitCode = 1;
  } finally {
    report.finished = new Date().toISOString();
    await fs.writeFile(path.join(output, 'report.json'), JSON.stringify(report, null, 2));
    await browser.close();
  }
})();
