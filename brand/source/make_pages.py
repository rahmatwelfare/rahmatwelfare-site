# Builds the secondary pages (privacy policy, thank-you) from the main pages' head, header and footer,
# so they always match the site's design. Run from the repo root: python3 brand/source/make_pages.py
import re, os, json
ROOT = os.path.join(os.path.dirname(__file__), '..', '..', 'rahmatwelfare')
PAGES = json.load(open(os.path.join(os.path.dirname(__file__), 'pages.json'), encoding='utf-8'))

EXTRA_CSS = """
.page-main{padding-block:calc(84px + clamp(40px,6vw,72px)) clamp(64px,9vw,110px)}
.legal{max-width:760px}
.legal h1{font-family:var(--font-display);font-weight:500;font-size:var(--step-3);line-height:1.15;margin:0 0 10px;color:var(--ink)}
.legal .updated{color:var(--ink-soft);font-size:.92rem;margin:0 0 32px}
.legal h2{font-family:var(--font-display);font-weight:500;font-size:var(--step-1);margin:34px 0 10px;color:var(--ink)}
.legal p,.legal li{color:var(--ink-soft)}
.legal ul{padding-inline-start:1.2em;display:grid;gap:6px}
.legal a{color:var(--leaf)}
[dir="rtl"] .legal h1,[dir="rtl"] .legal h2{font-family:var(--font-ur-body,var(--font-urdu));line-height:1.9}
[dir="rtl"] .legal p,[dir="rtl"] .legal li{line-height:2.1}
.ty{max-width:680px;text-align:center;margin-inline:auto}
.ty p+p{margin-top:12px}
.ty h1{font-family:var(--font-display);font-weight:500;font-size:var(--step-3);line-height:1.15;margin:0 0 14px;color:var(--ink)}
.ty p{color:var(--ink-soft)}
.ty .share{margin:34px 0 0;padding:26px;border:1px solid var(--line);border-radius:12px;background:var(--card)}
.ty .share h2{font-family:var(--font-display);font-weight:500;font-size:var(--step-1);margin:0 0 6px;color:var(--ink)}
.ty .share-btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:16px}
.ty .ur-block{margin-top:44px;padding-top:30px;border-top:1px solid var(--line)}
.ty .ur-block p,.ty .ur-block h2{font-family:var(--font-urdu);line-height:2.1}
.ty .ur-block h2{font-size:var(--step-1);font-weight:500;color:var(--ink);margin:0 0 6px}
"""

MINI_JS = """<script>
(function(){
  var UR=document.documentElement.lang==='ur',h=document.querySelector('.site-header');
  function onScroll(){var nv=document.getElementById('nav'),d=window.scrollY>24||(nv&&nv.classList.contains('open'));h.classList.toggle('scrolled',d);document.body.classList.toggle('header-dark',d)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
  var t=document.getElementById('menu-toggle'),n=document.getElementById('nav');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o);t.textContent=o?(UR?'بند کریں':'Close'):(UR?'مینیو':'Menu');onScroll()});document.addEventListener('click',function(e){if(n.classList.contains('open')&&!h.contains(e.target)){e.preventDefault();e.stopPropagation();n.classList.remove('open');t.setAttribute('aria-expanded','false');t.textContent=UR?'مینیو':'Menu';onScroll()}},true);}
  var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
</script>"""

def parts(src):
    head = src[:src.index('</head>')]
    body_start = src.index('<body>')
    header = src[body_start:src.index('<main id="main">')]
    footer = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
    return head, header, footer

def localize(block, base, depth_assets):
    block = re.sub(r'href="#top"', f'href="{base}"', block)
    block = re.sub(r'href="#(?!main)([a-z-]+)"', lambda m: f'href="{base}#{m.group(1)}"', block)
    block = block.replace('src="../assets/', 'src="/assets/').replace('src="assets/', 'src="/assets/')
    block = block.replace('href="../assets/', 'href="/assets/').replace('href="assets/', 'href="/assets/')
    return block

for page in PAGES:
    lang = page['lang']
    src = open(os.path.join(ROOT, 'index.html' if lang == 'en' else 'ur/index.html'), encoding='utf-8').read()
    head, header, footer = parts(src)
    base = '/' if lang == 'en' else '/ur/'
    head = localize(head, base, 0)
    head = re.sub(r'<title>.*?</title>', f"<title>{page['title']}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{page["description"]}">', head)
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://rahmatwelfare.org{page["path"]}">', head)
    head = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', head)
    head = re.sub(r'<meta property="og:[^>]*>\n?', '', head)
    head = re.sub(r'<meta name="twitter:card"[^>]*>\n?', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', head, flags=re.S)
    if page.get('noindex'):
        head += '<meta name="robots" content="noindex">\n'
    head = head.replace('</style>', EXTRA_CSS + '</style>', 1)
    header = localize(header, base, 0)
    footer = localize(footer, base, 0)
    # language toggle points at the same page in the other language
    if page.get('alt'):
        if lang == 'en':
            header = header.replace('href="/ur/" lang="ur"', f'href="{page["alt"]}" lang="ur"')
            footer = footer.replace('href="/ur/" lang="ur"', f'href="{page["alt"]}" lang="ur"')
        else:
            header = header.replace('href="/" lang="en"', f'href="{page["alt"]}" lang="en"')
            footer = footer.replace('href="/" lang="en"', f'href="{page["alt"]}" lang="en"')
    body = open(os.path.join(os.path.dirname(__file__), page['body']), encoding='utf-8').read()
    extra_js = open(os.path.join(os.path.dirname(__file__), page['js']), encoding='utf-8').read() if page.get('js') else ''
    html = f"{head}</head>\n{header}<main id=\"main\" class=\"page-main\">\n{body}\n</main>\n\n{footer}\n{MINI_JS}\n{extra_js}\n</body>\n</html>\n"
    out = os.path.join(ROOT, page['path'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', out)
