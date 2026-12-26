# Builds ar/index.html and sitemap.xml from index.html. Run after editing index.html:  python build.py
import os, re, html

SITE = 'https://mostafammalik.github.io/crocodiles-swimming-academy/'  # change here and in index.html for a new domain
TITLE = 'تعليم السباحة في الرياض | أكاديمية كروكودايلز للسباحة'
DESC = 'دروس سباحة في الرياض للأطفال والرضع والرجال والسيدات وذوي الهمم. تدريب جماعي وخاص في العليا والسليمانية والمجمعات السكنية.'

s = open('index.html', encoding='utf-8').read()

def sub(pattern, repl, count=1):
    global s
    s, n = re.subn(pattern, repl, s, count=count, flags=re.S)
    assert n, 'not found: ' + pattern

sub(r'<html lang="en" dir="ltr">', '<html lang="ar" dir="rtl">')
sub(r'<title>.*?</title>', f'<title>{TITLE}</title>')
for attr in ('name="description"', 'property="og:description"'):
    sub(f'<meta {attr} content="[^"]*">', f'<meta {attr} content="{DESC}">')
sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">')
sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}ar/">')
sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}ar/">')
sub(r'content="en_US"', 'content="ar_SA"')

# element text
sub(r"<(\w+)([^<>]*?) data-ar-html='([^']*)'([^<>]*)>.*?</\1>", lambda m: f'<{m[1]}{m[2]}{m[4]}>{m[3]}</{m[1]}>', 0)
sub(r'<(\w+)([^<>]*?) data-ar="([^"]*)"([^<>]*)>.*?</\1>', lambda m: f'<{m[1]}{m[2]}{m[4]}>{m[3]}</{m[1]}>', 0)
# image descriptions
sub(r' alt="[^"]*" data-ar-alt="([^"]*)"', r' alt="\1"', 0)
sub(r'alt="Crocodiles Swimming Academy"', 'alt="أكاديمية كروكودايلز للسباحة"', 0)
sub(r'aria-label="Menu"', 'aria-label="القائمة"')

# language link and paths (the page lives one folder down)
sub(r'href="ar/" hreflang="ar" aria-label="العربية"', 'href="../" hreflang="en" aria-label="English"')
sub(r'<span id="lang-code">EN</span>', '<span id="lang-code">AR</span>')
sub(r'(src|srcset|href)="(assets/|style\.css|script\.js)', r'\1="../\2', 0)
assert 'data-ar' not in s

os.makedirs('ar', exist_ok=True)
open('ar/index.html', 'w', encoding='utf-8').write(s)

urls = ''.join(
    f'  <url><loc>{u}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}"/>'
    f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}ar/"/></url>\n' for u in (SITE, SITE + 'ar/'))
open('sitemap.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
    'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
print('built ar/index.html and sitemap.xml')
