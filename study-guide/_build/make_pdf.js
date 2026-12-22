// Usage: node make_pdf.js <html> <pdf> [footer label]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, dst, label = 'Tài liệu phòng thi'] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(src));
  await p.emulateMedia({ media: 'print', colorScheme: 'light' });
  await p.pdf({ path: dst, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:7px;width:100%;text-align:center;font-family:DejaVu Sans">CO5317 · ' + label + ' · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  console.log('errors:', errs.length ? errs : 'none');
  await b.close();
})();
