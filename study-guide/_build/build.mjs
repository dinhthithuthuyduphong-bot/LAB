// Build the study-guide pages: concatenate src parts and pre-render LaTeX to MathML with KaTeX,
// so the published HTML needs no CDN or network (MathML is rendered natively by browsers).
// Usage: node build.mjs <outDir>
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const katex = require("katex");

const here = path.dirname(new URL(import.meta.url).pathname);
const outDir = process.argv[2] || path.join(here, "out");
fs.mkdirSync(outDir, { recursive: true });

const pages = {
  "index.html": ["index_01_head", "index_02_theory_a", "index_03_theory_b", "index_034_theory_c", "index_035_ex_a", "index_036_ex_b", "index_04_labs_a", "index_05_labs_b", "index_06_script"],
  "quiz.html": ["quiz_01_head", "quiz_02_clusters", "quiz_04_script"],
  "checklist.html": ["checklist_01"],
  "tongon.html": ["tongon_01"],
  "phongthi.html": ["phongthi_01_head","phongthi_02_labs_a","phongthi_03_labs_b","phongthi_04_ex","phongthi_05_tail"],
  "sosanh.html": ["sosanh_01_head","sosanh_02_body","sosanh_03_tail"],
};

const decode = s => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
let count = 0;
function render(tex, display, where) {
  try {
    count++;
    return katex.renderToString(decode(tex), { displayMode: display, output: "mathml", throwOnError: true, strict: "ignore" });
  } catch (e) {
    console.error(`KaTeX error in ${where}: ${e.message}\n  ${tex}`);
    process.exit(1);
  }
}
function convert(html, where) {
  // split out regions that must not be touched
  const parts = html.split(/(<script[\s\S]*?<\/script>|<pre[\s\S]*?<\/pre>|<style[\s\S]*?<\/style>|<textarea[\s\S]*?<\/textarea>)/);
  return parts.map((p, i) => {
    if (i % 2 === 1) return p;
    p = p.replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => render(t, true, where));
    p = p.replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => render(t, false, where));
    return p;
  }).join("");
}

for (const [page, parts] of Object.entries(pages)) {
  const files = parts.map(p => path.join(here, "src", p + ".html"));
  if (!files.every(f => fs.existsSync(f))) { console.log(`skip ${page} (missing parts)`); continue; }
  const before = count;
  const html = convert(files.map(f => fs.readFileSync(f, "utf8")).join("\n"), page);
  const leftover = html.replace(/<script[\s\S]*?<\/script>|<pre[\s\S]*?<\/pre>/g, "").match(/\\\(|\\\[/g);
  if (leftover) { console.error(`${page}: unconverted math delimiters remain`); process.exit(1); }
  fs.writeFileSync(path.join(outDir, page), html);
  console.log(`${page}: ${(html.length / 1024).toFixed(0)} KB, ${count - before} formulas`);
}
