import json
M=json.load(open('/tmp/claude-0/-home-claude/867d1442-31dc-553f-a5d1-ac657bb881d2/scratchpad/map/map.json'))
pt=M['pt']; fx,fy=pt['faisalabad']
def svg(lang):
    ur=lang=='ur'
    L={'en':dict(country='PAKISTAN',fsd='Faisalabad',lhr='Lahore',isb='Islamabad',khi='Karachi',aria='Hand-drawn map of Pakistan with Faisalabad marked in Punjab'),
       'ur':dict(country='پاکستان',fsd='فیصل آباد',lhr='لاہور',isb='اسلام آباد',khi='کراچی',aria='پاکستان کا ہاتھ سے بنا نقشہ جس میں پنجاب میں فیصل آباد کی نشاندہی کی گئی ہے')}[lang]
    fill=''.join(f'<path d="{d}"/>' for d in M['fill'])
    line=''.join(f'<path d="{d}" pathLength="1"/>' for d in M['outline'])
    ring=''.join(f'<path d="{d}" pathLength="1"/>' for d in M['ring'])
    def city(k,label,dx,dy,anchor):
        x,y=pt[k]; return f'<circle class="mp-city" cx="{x}" cy="{y}" r="4"/><text class="mp-label" x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{label}</text>'
    # text-anchor in RTL svg text: keep explicit direction
    return (f'<svg class="pkmap" viewBox="0 0 {M["W"]} {M["H"]}" role="img" aria-label="{L["aria"]}" direction="ltr">'
      f'<g class="mp-fill">{fill}</g><g class="mp-line">{line}</g>'
      f'<text class="mp-country" x="215" y="345" text-anchor="middle">{L["country"]}</text>'
      + city('islamabad',L['isb'],10,-8,'start') + city('lahore',L['lhr'],10,18,'start') + city('karachi',L['khi'],12,5,'start') +
      ''
      f'<circle class="mp-pulse" cx="{fx}" cy="{fy}" r="10"/><circle class="mp-dot" cx="{fx}" cy="{fy}" r="10"/>'
      f'<text class="mp-label mp-main" x="{fx-17}" y="{fy+8}" text-anchor="end">{L["fsd"]}</text></svg>')
CSS=''':root{--accent:#9A6B1F}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--accent:#D9A94F}}
:root[data-theme="dark"]{--accent:#D9A94F}
.pkmap-fig{margin:28px 0 0;max-width:420px}
.pkmap{width:100%;height:auto;display:block;overflow:visible}
.pkmap .mp-fill path{fill:none;stroke:color-mix(in srgb,var(--leaf) 20%,transparent);stroke-width:1}
.pkmap .mp-line path,.pkmap .mp-ring path{fill:none;stroke:var(--leaf);stroke-linecap:round;stroke-linejoin:round}
.pkmap .mp-line path{stroke-width:2}
.pkmap .mp-ring path{stroke-width:2;stroke:color-mix(in srgb,var(--leaf) 80%,var(--ink))}
.pkmap .mp-country{font:500 13px var(--font-body);letter-spacing:.32em;fill:color-mix(in srgb,var(--leaf) 55%,transparent)}
.pkmap .mp-city{fill:var(--ink-soft)}
.pkmap .mp-label{font:500 15px var(--font-body);fill:var(--ink-soft);paint-order:stroke;stroke:var(--paper);stroke-width:5px;stroke-linejoin:round}
.pkmap .mp-main{font:italic 500 24px var(--font-display);fill:var(--leaf)}
.pkmap .mp-dot{fill:var(--accent);stroke:var(--paper);stroke-width:3}
.pkmap .mp-pulse{fill:var(--accent);opacity:.35;transform-box:fill-box;transform-origin:center;animation:mppulse 2.4s ease-out infinite}
@keyframes mppulse{0%{transform:scale(1);opacity:.4}80%,100%{transform:scale(3.2);opacity:0}}
.pkmap-js .pkmap .mp-line path,.pkmap-js .pkmap .mp-ring path{stroke-dasharray:1;stroke-dashoffset:1}
.pkmap-js .pkmap .mp-fill,.pkmap-js .pkmap text,.pkmap-js .pkmap circle{opacity:0}
.pkmap-js .pkmap.drawn .mp-line path{transition:stroke-dashoffset 2.2s ease-in-out;stroke-dashoffset:0}
.pkmap-js .pkmap.drawn .mp-ring path{transition:stroke-dashoffset .9s ease-out 2.3s;stroke-dashoffset:0}
.pkmap-js .pkmap.drawn .mp-fill{transition:opacity 1s ease 1.4s;opacity:1}
.pkmap-js .pkmap.drawn text,.pkmap-js .pkmap.drawn circle{transition:opacity .6s ease 2s;opacity:1}
.pkmap-js .pkmap.drawn .mp-pulse{opacity:.35}
.pkmap-cap{margin-top:10px;font-size:var(--step--1);color:var(--ink-soft);max-width:36ch}
[dir="rtl"] .pkmap .mp-label{font-family:var(--font-ur-body);font-size:17px}
[dir="rtl"] .pkmap .mp-main{font-family:var(--font-ur-body);font-style:normal;font-size:24px}
[dir="rtl"] .pkmap .mp-country{font-family:var(--font-ur-body);letter-spacing:0;font-size:18px}
[dir="rtl"] .pkmap-cap{line-height:2}
@media (max-width:860px){.pkmap-fig{max-width:340px;margin-inline:auto}}
@media (prefers-reduced-motion:reduce){.pkmap-js .pkmap *{opacity:1!important;stroke-dashoffset:0!important;transition:none!important}.pkmap .mp-pulse{display:none}}
'''
CAP={'en':'Faisalabad, Punjab: Pakistan’s third-largest city, and home to <strong>Rahmat Medical Center &amp; Hospital</strong>.',
     'ur':'فیصل آباد، پنجاب: پاکستان کا تیسرا بڑا شہر، اور <strong>رحمت میڈیکل سینٹر اینڈ ہسپتال</strong> کا مقام۔'}
JS='''  (function(){var m=document.querySelector('.pkmap');if(!m)return;
    if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    document.documentElement.classList.add('pkmap-js');
    var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){m.classList.add('drawn');o.disconnect()}})},{threshold:.35});o.observe(m)})();
'''
base='/home/claude/rahmatwelfare-site/rahmatwelfare/'
for path,lang in [('index.html','en'),('ur/index.html','ur')]:
    s=open(base+path,encoding='utf-8').read()
    i=s.index('id="why-title"'); j=s.index('</h2>',i)+5
    fig=f'\n        <figure class="pkmap-fig">{svg(lang)}<figcaption class="pkmap-cap">{CAP[lang]}</figcaption></figure>'
    s=s[:j]+fig+s[j:]
    s=s.replace('.why-quote em{',CSS+'.why-quote em{',1)
    anchor="  document.querySelectorAll('[data-fund]').forEach(function(a){a.addEventListener('click',function(){setFund(a.getAttribute('data-fund'))})});\n"
    open(base+path,'w',encoding='utf-8').write(s); print(path,'ok',len(fig))
