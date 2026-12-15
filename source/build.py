# Construit l'appli installable (index.html + sw.js à la racine) à partir de source/budget-claude.html
# Usage : python3 source/build.py
import re,pathlib
here=pathlib.Path(__file__).resolve().parent
src=here/'budget-claude.html'
root=here.parent
s=src.read_text()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
s=re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n','''<meta name="theme-color" content="#1a0f1f">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Budget">
<link rel="manifest" href="manifest.json">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
''',s,count=1)
r('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
r('<style>','''<style>
@font-face{font-family:"Inter";font-weight:100 900;font-display:swap;src:url(fonts/inter.woff2) format("woff2")}
@font-face{font-family:"Inter Tight";font-weight:100 900;font-display:swap;src:url(fonts/inter-tight.woff2) format("woff2")}
body{padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}''')
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
msg='Vos chiffres restent uniquement sur cet appareil : personne d’autre ne les voit. Pensez à exporter une sauvegarde de temps en temps.'
s=s.replace('Sauvegarde en ligne indisponible : vos chiffres sont gardés seulement dans ce navigateur.',msg)
r('</script>\n</body>','''</script>
<script>
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
navigator.storage?.persist?.().catch(()=>{});
</script>
</body>''')
out=root/'index.html'
out.write_text(s)
v=__import__('hashlib').sha1(s.encode()).hexdigest()[:8]
sw=(root/'sw.js')
sw.write_text(sw.read_text().split('\n',1)[1] if sw.exists() and sw.read_text().startswith('const V=') else sw.read_text())
sw.write_text("const V='budget-"+v+"';\n"+sw.read_text())
print('ok',v)
