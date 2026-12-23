// Render every <dir>/<slug>/*.html to creatives/<slug>/*.png at 1080x1350.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const src = path.resolve(process.argv[2]), dst = path.resolve(__dirname, '..', 'creatives');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const slug of fs.readdirSync(src)) {
    fs.mkdirSync(path.join(dst, slug), { recursive: true });
    for (const f of fs.readdirSync(path.join(src, slug)).filter(f => f.endsWith('.html'))) {
      await p.goto('file://' + path.join(src, slug, f)); await p.waitForTimeout(150);
      await p.screenshot({ path: path.join(dst, slug, f.replace('.html', '.png')) });
    }
  }
  await b.close();
})();
