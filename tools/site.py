#!/usr/bin/env python3
"""spriteer.com: the home, where a face drawn on the page goes to war (founder 2026-12-26, RDM-web-two-pairs-and-ga-home). Python only, no install.

  python3 tools/site.py     # writes the home in 19 languages, the forwarding pages of what is gone, sitemap.xml

Words: tools/words.json, the app's own translations (Spriteer Localizable.xcstrings and War.xcstrings).
Look and life: draw/site.css, draw/draw.js. Pictures in draw/: screens of 4.4, and the war map of pythoneer.io.
Ways out of the page: the App Store (ct=web-sp-home) and Pythoneer's banner. /support/, /privacy/ and /c/ (the app's challenge
links, with css/site.css and js/) are not made here.
"""
import html, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
ORIGIN, V = 'https://spriteer.com', '2'
WORDS = json.load(open('tools/words.json')); LANGS = list(WORDS)
KEYS = ('h1', 'army', 'code', 'support', 'privacy')   # the words on the page
esc = lambda s: html.escape(s, quote=True)
place = lambda l: '/' if l == 'en' else f'/{l.lower()}/'
STORE = 'https://apps.apple.com/app/apple-store/id6796374506?pt=127703987&amp;ct=web-sp-home&amp;mt=8'
BEACON = '''<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "22ac580328004149a0c8370a0eeda913"}'></script>'''
ORG = {'@type': 'Organization', '@id': 'https://swiftian.com/#org', 'name': 'Swiftian Inc.', 'url': 'https://swiftian.com/', 'logo': 'https://swiftian.com/apple-touch-icon.png'}
GONE = ['moments'] + [f'{l.lower()}/moments' for l in LANGS[1:]]

def home(l):
    w = WORDS[l]; url = ORIGIN + place(l); dot = '' if l == 'th' else '。' if l[:2] in ('ja', 'zh') else '।' if l == 'hi' else '.'
    title = 'Spriteer · ' + w['h1']; desc = f'{w["h1"]}{dot} {w["army"]}{dot}'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': ORIGIN + '/#site', 'name': 'Spriteer', 'url': ORIGIN + '/', 'publisher': {'@id': ORG['@id']}},
        {'@type': 'SoftwareApplication', 'name': 'Spriteer', 'url': 'https://apps.apple.com/app/id6796374506', 'image': ORIGIN + '/icon-app.png', 'operatingSystem': 'iOS, iPadOS, macOS',
         'applicationCategory': 'DesignApplication', 'description': 'Draw 8×8 pixel characters and send them to war as your army.', 'author': {'@id': ORG['@id']}, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, ORG]}
    alt = ''.join(f'<link rel="alternate" hreflang="{m}" href="{ORIGIN}{place(m)}">\n' for m in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}/">\n'
    t = (lambda k: f' data-w="{k}"') if l == 'en' else (lambda k: '')
    return f'''<!doctype html>
<html lang="{l}"{' dir="rtl"' if l == 'ar' else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#e6effc">
<link rel="canonical" href="{url}">
{alt}<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v=20261108">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=20261108">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png?v=20261108">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=20261108">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Spriteer">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{ORIGIN}/og.png?v={V}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/draw/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<!-- made by tools/site.py -->
<main>
<section class="hero">
<h1{t('h1')}>{esc(w['h1'])}</h1>
<div class="desk" dir="ltr"><canvas id="grid" width="8" height="8" role="img" aria-label="8 × 8"></canvas><div class="paint" id="paint"></div></div>
<div class="field"><canvas id="field" width="200" height="128" aria-hidden="true"></canvas></div>
<a class="store" href="{STORE}" data-at="top"><img src="/icon-app.png" width="56" height="56" alt=""><span><b>Spriteer</b>App Store</span></a>
</section>
<section class="war"><h2{t('army')}>{esc(w['army'])}</h2>
<div class="screens" dir="ltr"><img src="/draw/army.webp" width="720" height="1565" loading="lazy" alt="Spriteer: {esc(w['h1'])}"><img src="/draw/fight.webp" width="720" height="1565" loading="lazy" alt="Spriteer: {esc(w['army'])}"><img src="/draw/won.webp" width="720" height="1565" loading="lazy" alt="Spriteer: {esc(w['won'])}"></div>
<a class="store" href="{STORE}" data-at="end"><img src="/icon-app.png" width="56" height="56" alt=""><span><b>Spriteer</b>App Store</span></a>
</section>
</main>
<a class="partner" href="https://pythoneer.io{place(l)}"><span class="say"><b{t('code')}>{esc(w['code'])}</b><span>Pythoneer</span></span><img src="/draw/map.png" width="136" height="152" loading="lazy" alt=""></a>
<footer><span dir="ltr">© 2026 Swiftian Inc.</span><a href="/support/"{t('support')}>{esc(w['support'])}</a><a href="/privacy/"{t('privacy')}>{esc(w['privacy'])}</a></footer>
{SWAP if l == "en" else ""}<script type="module" src="/draw/draw.js?v={V}"></script>
<script type="module" src="/js/track.js"></script>
{BEACON}
</body>
</html>
'''


SWAP = '''<script>
(function () {   // the visitor's own language on the English address; /ko/, /ja/ ... are the same page for search
  var H = ''' + json.dumps({l: {k: w[k] for k in KEYS} for l, w in WORDS.items() if l != 'en'}, ensure_ascii=False, separators=(',', ':')) + ''', L = '';
  (navigator.languages || [navigator.language || 'en']).some(function (raw) {
    var l = raw.toLowerCase(), p = l.split('-')[0];
    p = p === 'zh' ? (/hant|tw|hk|mo/.test(l) ? 'zh-Hant' : 'zh-Hans') : p === 'pt' ? 'pt-BR' : p === 'in' ? 'id' : p;
    if (p === 'en' || H[p]) { L = p; return true; }
  });
  if (!H[L]) return;
  document.documentElement.lang = L; if (L === 'ar') document.documentElement.dir = 'rtl'; document.title = 'Spriteer · ' + H[L].h1;
  document.querySelectorAll('[data-w]').forEach(function (e) { e.textContent = H[L][e.dataset.w]; });
})();
</script>
'''


def forward(to):
    return f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>Spriteer</title><link rel="canonical" href="{ORIGIN}{to}"><meta http-equiv="refresh" content="0; url={to}"></head><body><p><a href="{to}">Spriteer</a></p></body></html>\n'


def write(path, s):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True); open(path, 'w').write(s)


for l in LANGS: write((place(l) + 'index.html').lstrip('/'), home(l))
gone = [g for g in GONE if os.path.isdir(g)]
for g in gone: write(g + '/index.html', forward('/' if g.count('/') == 0 else '/' + g.split('/')[0] + '/'))
pages = [place(l) for l in LANGS] + ['/support/', '/privacy/']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{ORIGIN}{p}</loc></url>\n' for p in pages) + '</urlset>\n')
print(f'{len(LANGS)} languages, {len(gone)} forwarding pages, {len(pages)} addresses in the sitemap')
