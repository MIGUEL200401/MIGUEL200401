# -*- coding: utf-8 -*-
"""Genera los SVG del perfil de GitHub de MIGUEL200401."""
import os, sys, textwrap

OUT = sys.argv[1]
A, A2 = "#2D8CFF", "#00C8FF"
BG, CARD, BORDER = "#05070D", "#0B1426", "#1C2C4C"
TXT, GRAY = "#F3F6FB", "#8C9AB3"
FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', 'Consolas', 'SFMono-Regular', Menlo, monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def save(rel, w, h, body, defs=""):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'font-family="{FONT}">\n<defs>{COMMON_DEFS}{defs}</defs>\n{body}\n</svg>\n')
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)


COMMON_DEFS = f"""
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/>
 <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glowBig" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="9" result="b"/>
 <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity=".55"/></filter>
<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient>
<linearGradient id="cardG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1A31"/><stop offset="1" stop-color="#08101F"/></linearGradient>
<linearGradient id="fadeLine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset=".6" stop-color="{A}" stop-opacity=".25"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></linearGradient>
"""

# ---------------------------------------------------------------- mascota
MASCOT_DEFS = f"""
<linearGradient id="shell" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#E3E9F4"/><stop offset="1" stop-color="#9FAEC8"/></linearGradient>
<linearGradient id="shellSide" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0A1A3A" stop-opacity=".35"/></linearGradient>
<linearGradient id="visor" x1="0" y1="0" x2=".2" y2="1"><stop offset="0" stop-color="#14254A"/><stop offset=".5" stop-color="#060C1D"/><stop offset="1" stop-color="#02040A"/></linearGradient>
<linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26385F"/><stop offset="1" stop-color="#0A1226"/></linearGradient>
<radialGradient id="hl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="thrust" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{A2}" stop-opacity=".9"/><stop offset=".5" stop-color="{A}" stop-opacity=".35"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></radialGradient>
<radialGradient id="sphere" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#D5DDEB"/><stop offset="1" stop-color="#8797B4"/></radialGradient>
<linearGradient id="arm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F7FC"/><stop offset="1" stop-color="#A9B7CF"/></linearGradient>
"""


def mascot():
    """Robot original 'MAP-01' (Miguel Andrés Pérez). Lienzo ~460x470."""
    return f"""
<g id="map01">
  <!-- plataforma holográfica -->
  <ellipse cx="230" cy="448" rx="150" ry="20" fill="{A}" opacity=".18" filter="url(#soft)"/>
  <ellipse cx="230" cy="446" rx="118" ry="15" fill="none" stroke="{A}" stroke-width="2.5" opacity=".75" filter="url(#glow)"/>
  <ellipse cx="230" cy="446" rx="80" ry="9" fill="none" stroke="{A2}" stroke-width="1.5" opacity=".6"/>
  <ellipse cx="230" cy="420" rx="46" ry="22" fill="url(#thrust)"/>

  <!-- brazo izquierdo (abajo) -->
  <path d="M152 292 C128 318 118 344 116 372" stroke="url(#arm)" stroke-width="30" stroke-linecap="round" fill="none"/>
  <path d="M152 292 C128 318 118 344 116 372" stroke="#fff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round" fill="none" transform="translate(-6,-2)"/>
  <circle cx="114" cy="384" r="21" fill="url(#sphere)"/>
  <circle cx="114" cy="384" r="21" fill="none" stroke="{A}" stroke-opacity=".5" stroke-width="2"/>

  <!-- brazo derecho (saludando) -->
  <path d="M308 290 C340 278 366 252 382 214" stroke="url(#arm)" stroke-width="30" stroke-linecap="round" fill="none"/>
  <path d="M308 290 C340 278 366 252 382 214" stroke="#fff" stroke-opacity=".5" stroke-width="6" stroke-linecap="round" fill="none" transform="translate(-4,-6)"/>
  <circle cx="388" cy="198" r="23" fill="url(#sphere)"/>
  <circle cx="388" cy="198" r="23" fill="none" stroke="{A}" stroke-opacity=".5" stroke-width="2"/>
  <path d="M372 176 L366 160 M388 172 L388 154 M404 176 L410 160" stroke="#B7C4DA" stroke-width="7" stroke-linecap="round"/>

  <!-- torso -->
  <path d="M150 272 Q150 254 170 254 L290 254 Q310 254 311 272 L322 382 Q324 408 298 408 L162 408 Q136 408 138 382 Z" fill="url(#shell)" filter="url(#shadow)"/>
  <path d="M150 272 Q150 254 170 254 L290 254 Q310 254 311 272 L322 382 Q324 408 298 408 L162 408 Q136 408 138 382 Z" fill="url(#shellSide)"/>
  <path d="M162 270 Q164 262 176 262 L222 262" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>
  <circle cx="150" cy="282" r="17" fill="url(#dark)"/><circle cx="150" cy="282" r="7" fill="{A}" filter="url(#glow)"/>
  <circle cx="311" cy="282" r="17" fill="url(#dark)"/><circle cx="311" cy="282" r="7" fill="{A}" filter="url(#glow)"/>
  <!-- panel del pecho -->
  <rect x="178" y="284" width="104" height="72" rx="18" fill="url(#visor)" stroke="#23427A" stroke-width="2"/>
  <text x="230" y="331" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="700" fill="{A2}" filter="url(#glow)">&lt;/&gt;</text>
  <text x="230" y="385" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="#5D6E90" font-weight="700">MAP-01</text>
  <!-- cuello -->
  <rect x="204" y="232" width="52" height="28" rx="9" fill="url(#dark)"/>
  <rect x="212" y="243" width="36" height="4" rx="2" fill="{A}" opacity=".8"/>

  <!-- antena -->
  <path d="M230 64 L230 34" stroke="#9AA8C2" stroke-width="5" stroke-linecap="round"/>
  <circle cx="230" cy="28" r="10" fill="{A2}" filter="url(#glowBig)"/>
  <circle cx="227" cy="25" r="3" fill="#fff" opacity=".9"/>

  <!-- diadema de audífonos -->
  <path d="M104 130 C104 20 356 20 356 130" stroke="#13203D" stroke-width="15" fill="none" stroke-linecap="round"/>
  <path d="M110 112 C118 40 342 40 350 112" stroke="#2E4677" stroke-width="3" fill="none" opacity=".9"/>

  <!-- cabeza -->
  <rect x="112" y="62" width="236" height="178" rx="78" fill="url(#shell)" filter="url(#shadow)"/>
  <rect x="112" y="62" width="236" height="178" rx="78" fill="url(#shellSide)"/>
  <ellipse cx="170" cy="92" rx="44" ry="16" fill="url(#hl)" transform="rotate(-18 170 92)" opacity=".9"/>
  <!-- visor -->
  <rect x="136" y="100" width="188" height="112" rx="52" fill="url(#visor)" stroke="#1F3B70" stroke-width="2.5"/>
  <path d="M160 116 Q200 104 250 108" stroke="#fff" stroke-opacity=".18" stroke-width="7" stroke-linecap="round" fill="none"/>
  <!-- ojos -->
  <rect x="179" y="136" width="26" height="36" rx="13" fill="{A2}" filter="url(#glow)"/>
  <rect x="255" y="136" width="26" height="36" rx="13" fill="{A2}" filter="url(#glow)"/>
  <circle cx="187" cy="146" r="4.5" fill="#fff"/><circle cx="263" cy="146" r="4.5" fill="#fff"/>
  <!-- sonrisa -->
  <path d="M212 188 Q230 200 248 188" stroke="{A2}" stroke-width="5" stroke-linecap="round" fill="none" filter="url(#glow)"/>
  <!-- mejillas -->
  <ellipse cx="166" cy="184" rx="10" ry="5" fill="{A}" opacity=".35"/>
  <ellipse cx="294" cy="184" rx="10" ry="5" fill="{A}" opacity=".35"/>

  <!-- audífonos -->
  <rect x="86" y="110" width="38" height="84" rx="19" fill="url(#dark)" stroke="#304A7C" stroke-width="2"/>
  <rect x="96" y="128" width="18" height="48" rx="9" fill="none" stroke="{A}" stroke-width="3" filter="url(#glow)"/>
  <rect x="336" y="110" width="38" height="84" rx="19" fill="url(#dark)" stroke="#304A7C" stroke-width="2"/>
  <rect x="346" y="128" width="18" height="48" rx="9" fill="none" stroke="{A}" stroke-width="3" filter="url(#glow)"/>
  <!-- micrófono -->
  <path d="M104 186 C108 226 140 236 170 230" stroke="#13203D" stroke-width="6" fill="none" stroke-linecap="round"/>
  <circle cx="174" cy="229" r="7" fill="{A2}" filter="url(#glow)"/>
</g>"""


save("mascota.svg", 460, 480,
     f'<rect width="460" height="480" rx="28" fill="{BG}"/>'
     f'<circle cx="230" cy="220" r="190" fill="{A}" opacity=".12" filter="url(#soft)"/>' + mascot(),
     MASCOT_DEFS)

# ---------------------------------------------------------------- banner
W, H = 1280, 460


def chip(x, y, label, w=None, hi=False):
    w = w or int(len(label) * 7.7 + 44)
    stroke = A if hi else "#24385F"
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="#0B1528" stroke="{stroke}" stroke-width="1.5"/>'
            f'<circle cx="{x+18}" cy="{y+18}" r="4" fill="{A2}" filter="url(#glow)"/>'
            f'<text x="{x+32}" y="{y+23}" font-size="15" fill="#C9D4E8" font-weight="600">{esc(label)}</text></g>'), w


grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 40)) + \
       "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 40))

chips, cx = "", 80
for lbl, hi in [("Frontend · Angular", True), ("ADSO · SENA", False), ("Yopal, Casanare · Colombia", False)]:
    c, w = chip(cx, 360, lbl, hi=hi)
    chips += c
    cx += w + 12

code = [("const", A), (" miguel", TXT), (" = {", GRAY)]
banner = f"""
<clipPath id="bclip"><rect width="{W}" height="{H}" rx="26"/></clipPath>
<g clip-path="url(#bclip)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g stroke="#13213D" stroke-width="1" opacity=".55" mask="url(#gridMask)">{grid}</g>
  <circle cx="1020" cy="250" r="260" fill="{A}" opacity=".22" filter="url(#soft)"/>
  <circle cx="1020" cy="250" r="150" fill="{A2}" opacity=".10" filter="url(#soft)"/>
  <circle cx="120" cy="40" r="160" fill="{A}" opacity=".08" filter="url(#soft)"/>
  <rect x="0" y="0" width="{W}" height="4" fill="url(#accent)"/>

  <!-- texto -->
  <rect x="80" y="86" width="34" height="3" fill="{A2}"/>
  <text x="126" y="93" font-size="15" letter-spacing="4" fill="{A2}" font-weight="700">DESARROLLADOR DE SOFTWARE JUNIOR</text>
  <text x="76" y="182" font-size="82" font-weight="800" fill="{TXT}" letter-spacing="1">MIGUEL <tspan fill="url(#accent)">ANDRÉS</tspan></text>
  <text x="80" y="230" font-size="26" fill="#C9D4E8" font-weight="600">Pérez Díaz  <tspan fill="{A}">/</tspan>  Frontend Developer · Angular</text>
  <rect x="80" y="266" width="4" height="58" rx="2" fill="url(#accent)"/>
  <text x="100" y="291" font-size="23" fill="{TXT}" font-style="italic" font-weight="300">“Desarrollando ideas,</text>
  <text x="100" y="319" font-size="23" fill="{TXT}" font-style="italic" font-weight="300">creando soluciones.”</text>
  {chips}

  <!-- ventana de código flotante -->
  <g transform="translate(700,250) rotate(-4)" filter="url(#shadow)">
    <rect width="210" height="128" rx="14" fill="#0A1324" fill-opacity=".92" stroke="#24406F" stroke-width="1.5"/>
    <circle cx="18" cy="18" r="4.5" fill="#3A4C70"/><circle cx="33" cy="18" r="4.5" fill="#3A4C70"/><circle cx="48" cy="18" r="4.5" fill="{A}"/>
    <g font-family="{MONO}" font-size="12.5">
      <text x="16" y="50"><tspan fill="{A}">const</tspan><tspan fill="{TXT}"> dev</tspan><tspan fill="{GRAY}"> = {{</tspan></text>
      <text x="30" y="70"><tspan fill="#8FB8FF">rol</tspan><tspan fill="{GRAY}">: </tspan><tspan fill="{A2}">'Frontend'</tspan><tspan fill="{GRAY}">,</tspan></text>
      <text x="30" y="90"><tspan fill="#8FB8FF">stack</tspan><tspan fill="{GRAY}">: [</tspan><tspan fill="{A2}">'Angular'</tspan><tspan fill="{GRAY}">],</tspan></text>
      <text x="30" y="110"><tspan fill="#8FB8FF">aprendiendo</tspan><tspan fill="{GRAY}">: </tspan><tspan fill="{A}">true</tspan></text>
    </g>
  </g>

  <g transform="translate(830,-4) scale(0.96)">{mascot()}</g>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="25" fill="none" stroke="#1C2C4C" stroke-width="2"/>
"""
grid_mask = f"""<radialGradient id="gm" cx=".72" cy=".5" r=".6"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="gridMask"><rect width="{W}" height="{H}" fill="url(#gm)"/></mask>"""
save("banner.svg", W, H, banner, MASCOT_DEFS + grid_mask)

# ---------------------------------------------------------------- divisor
save("divisor.svg", 1000, 24,
     f'<rect x="40" y="11" width="420" height="2" fill="url(#fadeR)"/>'
     f'<rect x="540" y="11" width="420" height="2" fill="url(#fadeL)"/>'
     f'<rect x="488" y="0" width="24" height="24" rx="5" transform="rotate(45 500 12) translate(5 5) scale(.6)" fill="none" stroke="{A}" stroke-width="3"/>'
     f'<circle cx="500" cy="12" r="3.5" fill="{A2}" filter="url(#glow)"/>',
     f'<linearGradient id="fadeR" x1="0" x2="1"><stop offset="0" stop-color="{A}" stop-opacity="0"/><stop offset="1" stop-color="{A}"/></linearGradient>'
     f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></linearGradient>')

# ---------------------------------------------------------------- títulos de sección
SECTIONS = [("01", "sobre-mi", "SOBRE MÍ", "Quién soy y qué me motiva"),
            ("02", "stack", "STACK TECNOLÓGICO", "Herramientas con las que construyo"),
            ("03", "proyectos", "PROYECTOS DESTACADOS", "Repositorios reales en los que he trabajado"),
            ("04", "trayectoria", "TRAYECTORIA", "Experiencia y formación"),
            ("05", "estadisticas", "ESTADÍSTICAS", "Actividad pública en GitHub"),
            ("06", "contacto", "CONTACTO", "Hablemos")]
for num, slug, title, sub in SECTIONS:
    tw = int(len(title) * 21.5)
    save(f"secciones/{slug}.svg", 1000, 76,
         f'<rect x="2" y="10" width="56" height="56" rx="14" fill="#0B1528" stroke="{A}" stroke-width="2"/>'
         f'<text x="30" y="46" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="700" fill="{A2}" filter="url(#glow)">{num}</text>'
         f'<text x="78" y="40" font-size="26" font-weight="800" letter-spacing="3" fill="{TXT}">{esc(title)}</text>'
         f'<text x="79" y="63" font-size="14.5" fill="{GRAY}">{esc(sub)}</text>'
         f'<rect x="{78 + tw + 24}" y="30" width="{998 - (78 + tw + 24)}" height="2" fill="url(#fadeLine)"/>')

# ---------------------------------------------------------------- sobre mí
about = ("Soy Miguel Andrés Pérez Díaz, estudiante de Análisis y Desarrollo de Software (ADSO) en el SENA "
         "y desarrollador de software junior. Me interesa construir aplicaciones web, desarrollar soluciones "
         "tecnológicas y aprender nuevas herramientas para crear proyectos útiles e innovadores.")
lines = textwrap.wrap(about, 92)
para = "".join(f'<text x="48" y="{112 + i*30}" font-size="18.5" fill="#D5DEEE">{esc(l)}</text>' for i, l in enumerate(lines))


def icon(kind, x, y):
    s = f'stroke="{A2}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    p = {
        "pin": f'<path d="M0 -9 C-6 -9 -9 -4.5 -9 0 C-9 6 0 13 0 13 C0 13 9 6 9 0 C9 -4.5 6 -9 0 -9 Z" {s}/><circle r="3" {s}/>',
        "cap": f'<path d="M-12 -2 L0 -8 L12 -2 L0 4 Z" {s}/><path d="M-7 1 L-7 7 Q0 11 7 7 L7 1" {s}/>',
        "code": f'<path d="M-5 -7 L-12 0 L-5 7 M5 -7 L12 0 L5 7" {s}/>',
        "spark": f'<path d="M0 -11 L3 -3 L11 0 L3 3 L0 11 L-3 3 L-11 0 L-3 -3 Z" {s}/>',
        "trophy": f'<path d="M-8 -10 H8 V-2 Q8 6 0 6 Q-8 6 -8 -2 Z M-8 -7 H-13 Q-13 0 -8 0 M8 -7 H13 Q13 0 8 0 M0 6 V11 M-6 12 H6" {s}/>',
        "bell": f'<path d="M-9 6 H9 Q6 3 6 -2 Q6 -10 0 -10 Q-6 -10 -6 -2 Q-6 3 -9 6 Z M-2.5 9 Q0 12 2.5 9" {s}/><path d="M12 -8 Q15 -3 12 2 M-12 -8 Q-15 -3 -12 2" {s}/>',
    }[kind]
    return (f'<g transform="translate({x},{y})"><rect x="-22" y="-22" width="44" height="44" rx="12" fill="#0E1D38" stroke="#24406F"/>{p}</g>')


tiles = [("pin", "UBICACIÓN", ["Yopal, Casanare", "Colombia"]),
         ("cap", "FORMACIÓN", ["Análisis y Desarrollo de", "Software (ADSO) · SENA"]),
         ("code", "ESPECIALIDAD", ["Frontend con Angular", "y TypeScript"]),
         ("spark", "INTERESES", ["Web, APIs, bases de datos,", "IA e integración (IoT)"])]
tbody = ""
for i, (ic, t, ls) in enumerate(tiles):
    x = 32 + i * 237
    tbody += (f'<rect x="{x}" y="226" width="224" height="112" rx="16" fill="#0A1222" stroke="#1C2C4C"/>'
              + icon(ic, x + 40, 262) +
              f'<text x="{x+72}" y="267" font-size="12.5" letter-spacing="2.2" font-weight="700" fill="{A}">{t}</text>'
              + "".join(f'<text x="{x+20}" y="{306 + j*21}" font-size="15" fill="{TXT}" font-weight="600">{esc(l)}</text>' for j, l in enumerate(ls)))
save("sobre-mi.svg", 1000, 370,
     f'<rect x="1" y="1" width="998" height="368" rx="22" fill="url(#cardG)" stroke="{BORDER}" stroke-width="2"/>'
     f'<rect x="1" y="1" width="998" height="4" rx="2" fill="url(#accent)" opacity=".9"/>'
     f'<text x="48" y="66" font-family="{MONO}" font-size="15" fill="{A}">// hola_mundo.ts</text>'
     f'<text x="952" y="66" text-anchor="end" font-family="{MONO}" font-size="15" fill="#3A4C70">● ● ●</text>'
     + para + tbody)

# ---------------------------------------------------------------- trayectoria
exp = [("trophy", "HACKATHON", "Hackathon Corocoro Casanare",
        ["Desarrollo de Corocoro IA: agente de", "inteligencia artificial con identidad", "llanera, presentado ante jurado."]),
       ("bell", "EXPERIENCIA · GOBERNACIÓN", "Alarmas y sensores",
        ["Instalación y programación de", "alarmas y sensores para la", "Gobernación en Aguazul, Casanare."]),
       ("cap", "FORMACIÓN", "ADSO · SENA",
        ["Tecnología en Análisis y", "Desarrollo de Software.", "Formación en curso."])]
eb = ""
for i, (ic, tag, title, ls) in enumerate(exp):
    x = 1 + i * 336
    eb += (f'<rect x="{x}" y="1" width="326" height="236" rx="20" fill="url(#cardG)" stroke="{BORDER}" stroke-width="2"/>'
           f'<rect x="{x+28}" y="1" width="70" height="3" fill="url(#accent)"/>'
           + icon(ic, x + 50, 56) +
           f'<text x="{x+84}" y="61" font-size="12.5" letter-spacing="2.4" font-weight="700" fill="{A}">{tag}</text>'
           f'<text x="{x+28}" y="118" font-size="19" font-weight="800" fill="{TXT}">{esc(title)}</text>'
           + "".join(f'<text x="{x+28}" y="{152 + j*24}" font-size="15.5" fill="{GRAY}">{esc(l)}</text>' for j, l in enumerate(ls)))
save("trayectoria.svg", 1000, 240, eb)

# ---------------------------------------------------------------- tarjetas de proyecto
PW, PH = 640, 430


def pill(x, y, label):
    w = int(len(label) * 7.6 + 24)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="#0E1D38" stroke="#24406F"/>'
            f'<text x="{x + w/2}" y="{y+19}" text-anchor="middle" font-size="13" font-weight="600" fill="#BFD3F5">{esc(label)}</text>'), w


def art_xchango():
    return f"""
<g transform="translate(320,112)">
  <rect x="-205" y="-58" width="150" height="104" rx="16" fill="#0E1D38" stroke="#2A4A80" stroke-width="2"/>
  <rect x="-190" y="-44" width="120" height="50" rx="9" fill="#13284D"/>
  <path d="M-160 -4 L-142 -26 L-128 -12 L-116 -22 L-96 -4 Z" fill="{A}" opacity=".7"/>
  <rect x="-190" y="16" width="80" height="8" rx="4" fill="#3A5A90"/><rect x="-190" y="30" width="50" height="7" rx="3.5" fill="#26406E"/>
  <rect x="55" y="-58" width="150" height="104" rx="16" fill="#0E1D38" stroke="#2A4A80" stroke-width="2"/>
  <circle cx="90" cy="-20" r="20" fill="#13284D"/><path d="M82 -20 L88 -14 L100 -28" stroke="{A2}" stroke-width="4" fill="none" stroke-linecap="round"/>
  <rect x="120" y="-34" width="70" height="8" rx="4" fill="#3A5A90"/><rect x="120" y="-18" width="48" height="7" rx="3.5" fill="#26406E"/>
  <rect x="70" y="16" width="120" height="8" rx="4" fill="#3A5A90"/><rect x="70" y="30" width="80" height="7" rx="3.5" fill="#26406E"/>
  <circle cx="0" cy="-6" r="40" fill="#0B1528" stroke="{A}" stroke-width="2.5" filter="url(#glow)"/>
  <path d="M-20 -14 H16 M8 -22 L16 -14 L8 -6 M20 4 H-16 M-8 -4 L-16 4 L-8 12" stroke="{A2}" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g>"""


def art_corocoro():
    # Corocoro (ibis) estilizado + burbujas de chat
    return f"""
<g transform="translate(320,112)">
  <rect x="-210" y="-60" width="420" height="120" rx="18" fill="#0E1D38" opacity=".6"/>
  <g transform="translate(-110,8)">
    <ellipse cx="0" cy="8" rx="44" ry="28" fill="#13284D" stroke="{A}" stroke-width="2.5"/>
    <circle cx="36" cy="-28" r="16" fill="#13284D" stroke="{A}" stroke-width="2.5"/>
    <path d="M30 -16 Q36 0 34 -6 M24 -16 Q30 -4 28 -2" stroke="#13284D" stroke-width="0"/>
    <path d="M24 -18 Q28 -2 22 -2" stroke="{A}" stroke-width="2.5" fill="none"/>
    <path d="M50 -30 Q86 -22 100 2" stroke="{A2}" stroke-width="5" fill="none" stroke-linecap="round" filter="url(#glow)"/>
    <circle cx="40" cy="-32" r="3.5" fill="{A2}"/>
    <path d="M-40 4 L-66 -6 L-58 14 Z" fill="#13284D" stroke="{A}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M-6 34 L-10 56 M12 34 L14 56" stroke="{A}" stroke-width="3" stroke-linecap="round"/>
  </g>
  <rect x="10" y="-46" width="190" height="40" rx="14" fill="#13284D" stroke="#2A4A80"/>
  <text x="26" y="-21" font-size="14" fill="{TXT}">¿Qué hago en Yopal?</text>
  <rect x="40" y="6" width="170" height="40" rx="14" fill="{A}" opacity=".9"/>
  <text x="56" y="31" font-size="14" fill="#fff" font-weight="600">¡Ajá, mi gente!</text>
</g>"""


def art_ventas():
    bars = "".join(f'<rect x="{-190 + i*34}" y="{40 - h}" width="22" height="{h}" rx="5" fill="{A if i in (3,5) else "#2A4A80"}"/>'
                   for i, h in enumerate([30, 46, 38, 70, 52, 86]))
    return f"""
<g transform="translate(320,112)">
  <rect x="-210" y="-60" width="230" height="120" rx="16" fill="#0E1D38" stroke="#2A4A80" stroke-width="2"/>
  <text x="-190" y="-34" font-size="13" fill="{GRAY}" font-weight="600">Ventas</text>
  {bars}
  <rect x="40" y="-60" width="170" height="120" rx="16" fill="#0E1D38" stroke="#2A4A80" stroke-width="2"/>
  <g font-family="{MONO}" font-size="13">
    <text x="56" y="-32"><tspan fill="{A2}">GET</tspan><tspan fill="{TXT}"> /api/v1/</tspan></text>
    <text x="56" y="-8"><tspan fill="#7CC4FF">POST</tspan><tspan fill="{GRAY}"> pedidos</tspan></text>
    <text x="56" y="16"><tspan fill="#7CC4FF">PUT</tspan><tspan fill="{GRAY}">  facturas</tspan></text>
    <text x="56" y="40"><tspan fill="{A}">JWT</tspan><tspan fill="{GRAY}">  ✓ auth</tspan></text>
  </g>
</g>"""


def art_beauty():
    return f"""
<g transform="translate(320,112)">
  <rect x="-200" y="-64" width="400" height="128" rx="14" fill="#0E1D38" stroke="#2A4A80" stroke-width="2"/>
  <rect x="-200" y="-64" width="400" height="24" rx="12" fill="#13284D"/>
  <circle cx="-184" cy="-52" r="4" fill="#3A4C70"/><circle cx="-170" cy="-52" r="4" fill="#3A4C70"/><circle cx="-156" cy="-52" r="4" fill="{A}"/>
  <rect x="-120" y="-58" width="200" height="12" rx="6" fill="#0B1528"/>
  <rect x="-184" y="-26" width="150" height="14" rx="7" fill="#3A5A90"/>
  <rect x="-184" y="-4" width="110" height="9" rx="4.5" fill="#26406E"/>
  <rect x="-184" y="16" width="70" height="26" rx="13" fill="{A}"/>
  <g transform="translate(90,6)" stroke="{A2}" stroke-width="3" fill="none" stroke-linecap="round" filter="url(#glow)">
    <path d="M-54 4 Q0 -34 54 4 Q0 30 -54 4 Z"/>
    <circle cx="0" cy="2" r="12"/>
    <path d="M-40 -12 L-48 -24 M-20 -22 L-24 -36 M0 -26 L0 -40 M20 -22 L24 -36 M40 -12 L48 -24"/>
  </g>
</g>"""


def art_nest():
    return f"""
<g transform="translate(320,112)">
  <g fill="#0E1D38" stroke="#2A4A80" stroke-width="2">
    <circle cx="-120" cy="-10" r="34"/><circle cx="0" cy="-30" r="34"/><circle cx="120" cy="-10" r="34"/><circle cx="-50" cy="44" r="26"/><circle cx="60" cy="44" r="26"/>
  </g>
  <g stroke="{A}" stroke-width="2.5" opacity=".8">
    <line x1="-88" y1="-18" x2="-34" y2="-26"/><line x1="34" y1="-26" x2="88" y2="-18"/>
    <line x1="-104" y1="20" x2="-70" y2="34"/><line x1="104" y1="20" x2="80" y2="34"/><line x1="-24" y1="44" x2="34" y2="44"/>
  </g>
  <g fill="{A2}" filter="url(#glow)"><circle cx="-120" cy="-10" r="9"/><circle cx="0" cy="-30" r="11"/><circle cx="120" cy="-10" r="9"/><circle cx="-50" cy="44" r="7"/><circle cx="60" cy="44" r="7"/></g>
</g>"""


PROJECTS = [
    ("xchango", "XchanGo", "MID-XCHANGO · Proyecto en equipo", art_xchango,
     ["Plataforma de trueques y servicios. Backend en Go con", "publicaciones, trueques, moderación, reportes y JWT."],
     ["Go", "Beego", "JWT", "Google OAuth2", "PostgreSQL"]),
    ("corocoro", "Corocoro IA", "corocoro-casanare · Hackathon", art_corocoro,
     ["Agente de IA con identidad llanera: lugares, noticias y", "contenido sobre Casanare desde un bot de Telegram."],
     ["Python", "FastAPI", "Telegram Bot", "APScheduler", "Docker"]),
    ("beauty-eyelashes", "Beauty Eyelashes", "proyecto_beauty-eyelashes · Frontend", art_beauty,
     ["Página web para un centro de belleza especializado", "en cejas y pestañas, construida con Angular."],
     ["Angular", "TypeScript", "HTML", "CSS"]),
    ("gestion-ventas", "Gestión de Ventas API", "Sistemas_de_Gestion_de_ventas_API_REST", art_ventas,
     ["API REST para gestión de ventas: clientes, pedidos,", "facturas y pagos, con JWT y documentación Swagger."],
     ["Python", "Django REST", "PostgreSQL", "JWT", "Swagger"]),
]
for slug, name, repo, art, desc, tech in PROJECTS:
    pills, px = "", 32
    for t in tech:
        p, w = pill(px, 332, t)
        pills += p
        px += w + 8
    body = (f'<clipPath id="pc"><rect width="{PW}" height="{PH}" rx="22"/></clipPath>'
            f'<g clip-path="url(#pc)"><rect width="{PW}" height="{PH}" fill="url(#cardG)"/>'
            f'<rect width="{PW}" height="226" fill="#060B16"/>'
            f'<g stroke="#12203A" opacity=".7">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="226"/>' for x in range(0, PW, 32))
            + "".join(f'<line x1="0" y1="{y}" x2="{PW}" y2="{y}"/>' for y in range(0, 226, 32)) + '</g>'
            f'<circle cx="320" cy="112" r="150" fill="{A}" opacity=".14" filter="url(#soft)"/>'
            + art() +
            f'<rect y="224" width="{PW}" height="2" fill="url(#accent)" opacity=".8"/></g>'
            f'<text x="32" y="262" font-size="25" font-weight="800" fill="{TXT}">{esc(name)}</text>'
            f'<rect x="20" y="18" width="{int(len(repo)*7.3+28)}" height="28" rx="8" fill="#0B1528" fill-opacity=".9" stroke="#24406F"/>'
            f'<text x="34" y="37" font-family="{MONO}" font-size="12" fill="{A2}">{esc(repo)}</text>'
            + "".join(f'<text x="32" y="{294 + i*22}" font-size="15" fill="{GRAY}">{esc(l)}</text>' for i, l in enumerate(desc))
            + pills +
            f'<rect x="32" y="376" width="{PW-64}" height="1" fill="#1C2C4C"/>'
            f'<text x="32" y="403" font-size="14.5" font-weight="700" fill="{A2}">Ver repositorio  →</text>'
            f'<text x="{PW-32}" y="403" text-anchor="end" font-size="13" fill="#4E5F80">github.com/MIGUEL200401</text>'
            f'<rect x="1" y="1" width="{PW-2}" height="{PH-2}" rx="21" fill="none" stroke="{BORDER}" stroke-width="2"/>')
    save(f"proyectos/{slug}.svg", PW, PH, body)

print("ok")
