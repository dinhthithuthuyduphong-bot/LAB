"""Fill <span class="pg" data-id="X"></span> with the PDF page number of the heading id="X".
Usage: python3 fill_pages.py page.html page.pdf   (rewrites page.html in place)
Run make_pdf.js before and after: the first PDF gives the page numbers, the second prints them."""
import re, subprocess, sys, html

src, pdf = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
norm = lambda s: re.sub(r"\s+", " ", s).strip()

pages = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.split("\f")
pages = [norm(p) for p in pages]

def heading_text(i):
    m = re.search(r'<(h[2-5]|section)[^>]*\bid="%s"[^>]*>(.*?)</\1>' % re.escape(i), t, re.S)
    if m and m.group(1) == "section":
        m2 = re.search(r"<h[2-5][^>]*>(.*?)</h[2-5]>", m.group(2), re.S)
        inner = m2.group(1)
    else:
        inner = m.group(2)
    return norm(html.unescape(re.sub(r"<[^>]+>", "", inner)))[:28]

found = {}
for i in sorted(set(re.findall(r'class="pg" data-id="([^"]+)"', t))):
    h = heading_text(i)
    hit = [n + 1 for n, p in enumerate(pages) if h in p]
    if not hit:
        sys.exit(f"heading not found in PDF: {i} {h!r}")
    found[i] = hit[-1]   # last hit: the table of contents also repeats titles
t = re.sub(r'<span class="pg" data-id="([^"]+)">[^<]*</span>',
           lambda m: f'<span class="pg" data-id="{m.group(1)}"> tr.{found[m.group(1)]}</span>', t)
open(src, "w", encoding="utf-8").write(t)
print(found)
