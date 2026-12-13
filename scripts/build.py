from pathlib import Path
import html, re
ROOT = Path(__file__).resolve().parents[1]
BASE = "https://cazallau.github.io/partir-turnos-web/"
def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
def markdown(text):
    blocks=[]
    for block in text.strip().split("\n\n"):
        if block.startswith("### "): blocks.append("<h3>"+inline(block[4:])+"</h3>")
        elif block.startswith("## "): blocks.append("<h2>"+inline(block[3:])+"</h2>")
        elif block.startswith("# "): blocks.append("<h1>"+inline(block[2:])+"</h1>")
        else: blocks.append("<p>"+inline(" ".join(block.splitlines()))+"</p>")
    return "\n".join(blocks)
def page(title, description, body, slug=""):
    prefix="../" if slug else "./"
    links="".join(f'<a href="{prefix}{path}"'+(' aria-current="page"' if slug==key else '')+f'>{label}</a>' for key,path,label in [("soporte","soporte/","Soporte"),("privacidad","privacidad/","Privacidad")])
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · Partir Turnos</title><meta name="description" content="{description}"><meta name="theme-color" content="#0b0e22"><meta name="referrer" content="strict-origin-when-cross-origin"><link rel="canonical" href="{BASE}{slug+'/' if slug else ''}"><link rel="icon" href="{prefix}assets/icon.png"><link rel="stylesheet" href="{prefix}assets/style.css"></head>
<body><a class="skip" href="#contenido">Saltar al contenido</a><header><div class="wrap"><a class="brand" href="{prefix}"><img src="{prefix}assets/icon.png" width="42" height="42" alt="">Partir Turnos</a><nav aria-label="Navegación principal">{links}</nav></div></header>
<main id="contenido">{body}</main><footer><div class="wrap"><p>© 2026 Antonio Jesús Cazalla Ureña</p><p><a href="{prefix}soporte/">Soporte</a> · <a href="{prefix}privacidad/">Privacidad</a></p></div></footer></body></html>'''
for slug,filename,title,description in [("privacidad","privacidad.md","Política de privacidad","Información sobre privacidad, datos locales, consultas de soporte y derechos en Partir Turnos."),("soporte","soporte.md","Soporte","Ayuda, preguntas frecuentes y contacto de soporte de Partir Turnos para iPhone y iPad.")]:
    target=ROOT/"docs"/slug;target.mkdir(exist_ok=True)
    body='<article class="wrap document">'+markdown((ROOT/"content"/filename).read_text())+'</article>'
    (target/"index.html").write_text(page(title,description,body,slug))
body='''<div class="wrap"><section class="hero"><div><p class="eyebrow">Para iPhone y iPad</p><h1>El tiempo,<br>bien repartido.</h1><p class="intro">Elige un periodo, divide los turnos y sortea los participantes. Partir Turnos hace el reparto por ti, incluso al cruzar la medianoche.</p><a class="button" href="soporte/">Ayuda y soporte</a></div><div class="app-art"><img src="assets/icon.png" width="240" height="240" alt="Icono de Partir Turnos: un calendario violeta"></div></section><section class="features" aria-label="Funciones"><div><h2>Un reparto equilibrado</h2><p>De 1 a 99 turnos, sin huecos ni solapamientos. Horarios claros, con horas y minutos.</p></div><div><h2>Un sorteo justo</h2><p>Añade nombres si quieres. Cada cálculo los asigna aleatoriamente, sin depender del orden de la lista.</p></div><div><h2>En tu dispositivo</h2><p>Sin crear una cuenta. Los turnos se calculan localmente. La analítica es opcional. Los anuncios solo pueden personalizarse si lo aceptas en Google y permites el rastreo en iOS. Consulta la <a href="./privacidad/">política de privacidad</a>.</p></div></section></div>'''
(ROOT/"docs/index.html").write_text(page("Información y soporte","Información, ayuda y privacidad de Partir Turnos: organiza periodos de tiempo y sortea participantes.",body))
print("Generadas 3 páginas estáticas en docs/.")
