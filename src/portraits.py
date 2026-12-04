"""Generátor stylizovaných portrétů (SVG) pro PŘÍPAD 719. Všechny postavy jsou fiktivní."""
import os
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'portraits')

def face(skin, shade, cx=300, cy=315, rx=112, ry=140, jaw=0):
    # obličej: tvar hlavy s bradou
    return f'''
  <path d="M{cx-rx},{cy-30} C{cx-rx},{cy-ry-20} {cx+rx},{cy-ry-20} {cx+rx},{cy-30}
           C{cx+rx},{cy+60} {cx+rx-25-jaw},{cy+ry-10} {cx},{cy+ry+8}
           C{cx-rx+25+jaw},{cy+ry-10} {cx-rx},{cy+60} {cx-rx},{cy-30} Z" fill="{skin}"/>
  <path d="M{cx+rx-8},{cy-20} C{cx+rx},{cy+60} {cx+rx-30-jaw},{cy+ry-10} {cx},{cy+ry+8}
           C{cx+40},{cy+ry-20} {cx+rx-40},{cy+60} {cx+rx-30},{cy-20} Z" fill="{shade}" opacity=".55"/>
  <ellipse cx="{cx-rx+2}" cy="{cy+5}" rx="16" ry="30" fill="{skin}"/>
  <ellipse cx="{cx+rx-2}" cy="{cy+5}" rx="16" ry="30" fill="{shade}"/>'''

def eyes(cx=300, y=300, gap=48, iris='#3a2a1e', lid='#2a1d17', w=22, female=False):
    s = ''
    for dx in (-gap, gap):
        x = cx + dx
        s += f'''
  <path d="M{x-w},{y} Q{x},{y-15} {x+w},{y} Q{x},{y+11} {x-w},{y} Z" fill="#f4efe8"/>
  <circle cx="{x}" cy="{y-1}" r="8.5" fill="{iris}"/><circle cx="{x}" cy="{y-1}" r="3.6" fill="#120c0a"/>
  <circle cx="{x+3}" cy="{y-4}" r="2" fill="#fff" opacity=".85"/>
  <path d="M{x-w-2},{y+1} Q{x},{y-17} {x+w+2},{y-1}" fill="none" stroke="{lid}" stroke-width="{4 if female else 3}" stroke-linecap="round"/>'''
        if female:
            s += f'<path d="M{x+w-2 if dx>0 else x-w+2},{y-2} l{8 if dx>0 else -8},-6" stroke="{lid}" stroke-width="3" stroke-linecap="round"/>'
    return s

def brows(cx=300, y=268, gap=48, col='#3b2a20', tilt=0, thick=7):
    s = ''
    for sgn in (-1, 1):
        x = cx + sgn*gap
        s += f'<path d="M{x-26*sgn},{y+6+tilt} Q{x},{y-8} {x+28*sgn},{y+2-tilt}" fill="none" stroke="{col}" stroke-width="{thick}" stroke-linecap="round"/>'
    return s

def nose(cx=300, y=300, shade='#c48d6e', l=55):
    return f'''<path d="M{cx-4},{y} Q{cx-10},{y+l-10} {cx-18},{y+l} Q{cx},{y+l+12} {cx+16},{y+l}" fill="none" stroke="{shade}" stroke-width="4" stroke-linecap="round"/>'''

def mouth(cx=300, y=398, col='#9b4a45', w=34, smile=0, full=False):
    if full:
        return f'''<path d="M{cx-w},{y} Q{cx},{y-12+smile} {cx+w},{y} Q{cx},{y+18+smile} {cx-w},{y} Z" fill="{col}"/>
  <path d="M{cx-w},{y} Q{cx},{y+4+smile} {cx+w},{y}" stroke="#5a2525" stroke-width="2" fill="none"/>'''
    return f'''<path d="M{cx-w},{y} Q{cx},{y+8+smile} {cx+w},{y}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'''

def frame(inner, bg1, bg2, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 750" width="600" height="750">
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></radialGradient>
    <linearGradient id="vign" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>
  </defs>
  <rect width="600" height="750" fill="url(#bg)"/>
  <g stroke="#ffffff" stroke-opacity=".07" stroke-width="2">{''.join(f'<line x1="0" y1="{y}" x2="600" y2="{y}"/>' for y in range(60,750,60))}</g>
  {inner}
  <rect width="600" height="750" fill="url(#vign)"/>
  <!-- {label} -->
</svg>'''

def shoulders(col, col2, cx=300, top=520):
    return f'''<path d="M60,750 C70,620 150,{top+20} {cx-70},{top} L{cx+70},{top} C450,{top+20} 530,620 540,750 Z" fill="{col}"/>
  <path d="M{cx+70},{top} C450,{top+20} 530,620 540,750 L420,750 C430,650 400,{top+60} {cx+60},{top+20} Z" fill="{col2}" opacity=".6"/>'''

# ---------- VIKTOR LÁNSKÝ (oběť) ----------
def viktor():
    skin, shade = '#e2b394', '#c08b6c'
    s = shoulders('#141416', '#000')
    s += f'<path d="M262,470 L262,540 Q300,560 338,540 L338,470 Z" fill="{shade}"/>'
    s += '<path d="M240,520 L300,610 L360,520 L345,515 L300,575 L255,515 Z" fill="#f3f0ea"/>'  # košile
    s += '<path d="M268,527 L300,545 L332,527 L332,553 L300,540 L268,553 Z" fill="#0b0b0c"/>'  # motýlek
    s += '<path d="M150,600 L240,520 L300,640 L250,750 L130,750 Z" fill="#1f1f23"/><path d="M450,600 L360,520 L300,640 L350,750 L470,750 Z" fill="#1f1f23"/>'
    s += face(skin, shade, jaw=-6)
    # stříbrné vlasy dozadu
    s += '<path d="M186,290 C175,180 230,140 300,138 C380,136 430,180 416,292 C405,240 390,215 360,205 C330,190 270,192 240,205 C210,220 195,250 186,290 Z" fill="#c9c9cf"/>'
    s += '<path d="M230,175 C270,160 330,158 380,178" stroke="#a5a5ad" stroke-width="5" fill="none"/><path d="M215,200 C260,180 340,176 400,205" stroke="#a5a5ad" stroke-width="4" fill="none"/>'
    s += brows(col='#9a9aa3', thick=8, tilt=-3)
    s += eyes(iris='#4b6175', lid='#3a2a22')
    s += nose(shade=shade, l=60)
    s += '<path d="M250,360 Q300,348 350,360" stroke="#b88569" stroke-width="3" fill="none" opacity=".6"/>'
    s += mouth(y=402, col='#8e4f45', w=30, smile=-3)
    s += '<path d="M235,330 Q240,370 255,380" stroke="#b07f63" stroke-width="2.5" fill="none" opacity=".7"/><path d="M365,330 Q360,370 345,380" stroke="#b07f63" stroke-width="2.5" fill="none" opacity=".7"/>'
    return frame(s, '#5a5f66', '#1d1f23', 'Viktor Lánský')

# ---------- KLÁRA LÁNSKÁ ----------
def klara():
    skin, shade = '#f0c9ae', '#d1a185'
    s = f'<path d="M262,470 L262,560 Q300,580 338,560 L338,470 Z" fill="{shade}"/>'
    s += '<path d="M60,750 C70,630 140,560 230,545 Q300,600 370,545 C460,560 530,630 540,750 Z" fill="#6d1622"/>'
    s += '<path d="M230,545 Q300,620 370,545 Q300,600 230,545 Z" fill="#4a0e17"/><path d="M400,560 C470,580 520,640 540,750 L450,750 C450,660 430,600 400,560Z" fill="#4a0e17" opacity=".7"/>'
    s += '<path d="M248,560 Q300,605 352,560" fill="none" stroke="#efe9dc" stroke-width="7" stroke-dasharray="1 11" stroke-linecap="round"/>'  # perly
    # vlasy - blond drdol (za hlavou)
    s += '<circle cx="300" cy="160" r="62" fill="#c9a15a"/>'
    s += face(skin, shade, rx=104, ry=136, jaw=4)
    s += '<path d="M192,300 C180,190 240,150 300,150 C370,150 425,195 410,300 C400,240 370,205 320,200 C300,230 250,240 210,255 C200,270 195,285 192,300 Z" fill="#d8b56c"/>'
    s += '<path d="M220,215 C260,190 330,185 390,220" stroke="#b58c45" stroke-width="4" fill="none"/>'
    s += '<circle cx="197" cy="345" r="7" fill="#f3efe6"/><circle cx="403" cy="345" r="7" fill="#f3efe6"/>'
    s += brows(col='#8a6a3e', thick=5, tilt=2, gap=46)
    s += eyes(iris='#5b7d6a', female=True, gap=46)
    s += nose(shade=shade, l=48)
    s += mouth(y=392, col='#8c1d2b', w=30, full=True, smile=-2)
    return frame(s, '#6e5a55', '#22191a', 'Klára Lánská')

# ---------- DANIEL KOVÁŘ ----------
def daniel():
    skin, shade = '#d9a888', '#b78061'
    s = shoulders('#1c2a44', '#0f1726')
    s += f'<path d="M260,470 L260,540 Q300,560 340,540 L340,470 Z" fill="{shade}"/>'
    s += '<path d="M245,520 L300,620 L355,520 L338,514 L300,580 L262,514 Z" fill="#e6ecf3"/>'
    s += '<path d="M290,560 L310,560 L318,750 L282,750 Z" fill="#7d1f2a"/><path d="M286,548 L314,548 L310,566 L290,566 Z" fill="#6a1923"/>'
    s += '<path d="M150,600 L245,520 L300,650 L255,750 L130,750 Z" fill="#24345a"/><path d="M450,600 L355,520 L300,650 L345,750 L470,750 Z" fill="#24345a"/>'
    s += face(skin, shade, rx=110, ry=140, jaw=-4)
    # strniště
    s += '<path d="M200,350 C205,420 250,455 300,463 C350,455 395,420 400,350 C385,400 350,425 300,428 C250,425 215,400 200,350 Z" fill="#3a2a22" opacity=".28"/>'
    # tmavé vlasy s pěšinkou
    s += '<path d="M188,300 C175,190 225,140 300,138 C385,136 432,190 413,300 C410,250 400,225 385,215 C330,215 260,200 235,180 C215,215 198,250 188,300 Z" fill="#231915"/>'
    s += '<path d="M235,180 C280,168 350,170 395,200 C380,170 340,148 300,146 C260,146 240,160 235,180Z" fill="#3a2a22"/>'
    s += '<path d="M262,150 C270,170 300,190 340,196" stroke="#120c0a" stroke-width="3" fill="none"/>'
    s += brows(col='#1e1512', thick=8, tilt=-4)
    s += eyes(iris='#3a2b20')
    s += nose(shade=shade, l=58)
    s += '<path d="M268,400 Q305,410 336,394" fill="none" stroke="#8e4f45" stroke-width="5" stroke-linecap="round"/>'  # pousmání
    return frame(s, '#4b5669', '#161b24', 'Daniel Kovář')

# ---------- MUDr. RICHARD HOLAN ----------
def holan():
    skin, shade = '#e8b9a0', '#c79179'
    s = shoulders('#121214', '#000')
    s += f'<path d="M258,470 L258,540 Q300,560 342,540 L342,470 Z" fill="{shade}"/>'
    s += '<path d="M240,520 L300,610 L360,520 L345,515 L300,575 L255,515 Z" fill="#f3f0ea"/>'
    s += '<path d="M266,527 L300,545 L334,527 L334,555 L300,540 L266,555 Z" fill="#5b1a24"/>'
    s += '<path d="M150,600 L240,520 L300,640 L250,750 L130,750 Z" fill="#1c1c20"/><path d="M450,600 L360,520 L300,640 L350,750 L470,750 Z" fill="#1c1c20"/>'
    s += '<path d="M385,610 l40,-8 l4,14 l-40,8 Z" fill="#c9b78a"/>'  # kapesníček
    s += face(skin, shade, rx=118, ry=140, jaw=-12)
    # pleš + šedé boky
    s += '<path d="M184,320 C176,260 186,230 200,215 C205,245 210,270 214,300 Z" fill="#b9b6b0"/><path d="M416,320 C424,260 414,230 400,215 C395,245 390,270 386,300 Z" fill="#a19e98"/>'
    s += '<path d="M240,190 Q300,170 360,190" stroke="#d6a58b" stroke-width="3" fill="none" opacity=".7"/>'
    # šedý plnovous
    s += '<path d="M196,345 C200,440 250,480 300,486 C350,480 400,440 404,345 C390,385 365,405 340,408 C320,398 280,398 260,408 C235,405 210,385 196,345 Z" fill="#c4c1bb"/>'
    s += '<path d="M262,388 Q300,376 338,388 Q320,398 300,396 Q280,398 262,388Z" fill="#aeaba5"/>'
    s += brows(col='#d1cec8', thick=9, tilt=3, y=264)
    s += eyes(iris='#5a4a3a', w=20)
    # kulaté brýle
    s += '<g fill="none" stroke="#7a5a2a" stroke-width="5"><circle cx="252" cy="300" r="34"/><circle cx="348" cy="300" r="34"/><path d="M286,298 Q300,288 314,298"/><path d="M218,296 L190,290"/><path d="M382,296 L410,290"/></g>'
    s += nose(shade=shade, l=62)
    s += '<path d="M276,412 Q300,420 324,412" stroke="#8e4f45" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return frame(s, '#5b5348', '#1c1915', 'MUDr. Richard Holan')

# ---------- LUCIE MARKOVÁ ----------
def lucie():
    skin, shade = '#f2cdb3', '#d4a387'
    # tmavé vlasy - zadní část mikádo
    s = '<path d="M178,300 C170,180 230,140 300,140 C372,140 432,180 422,300 C424,360 430,420 418,450 L378,452 L222,452 L182,450 C170,420 176,360 178,300 Z" fill="#2b1b16"/>'
    s += f'<path d="M264,470 L264,560 Q300,575 336,560 L336,470 Z" fill="{shade}"/>'
    s += '<path d="M60,750 C70,630 140,560 225,540 L300,640 L375,540 C460,560 530,630 540,750 Z" fill="#1f4a3a"/>'
    s += '<path d="M225,540 L300,640 L268,560 Z" fill="#163628"/><path d="M375,540 L300,640 L332,560 Z" fill="#163628"/>'
    s += '<path d="M150,610 L225,540 L300,650 L262,750 L140,750 Z" fill="#2a5d4a" opacity=".55"/>'
    s += '<path d="M268,560 L300,640 L332,560 Q300,580 268,560Z" fill="#0f2a1f"/>'  # top pod sakem
    s += '<path d="M440,620 l18,-6 l6,20 l-18,6Z" fill="#c8a14a"/>'  # brož
    s += face(skin, shade, rx=102, ry=134, jaw=6)
    # ofina + mikádo boky
    s += '<path d="M190,300 C188,200 240,160 300,158 C365,158 415,200 410,300 C405,260 395,235 380,225 C360,235 320,248 280,246 C250,245 225,238 212,232 C200,250 194,275 190,300 Z" fill="#3a2520"/>'
    s += '<path d="M190,300 C186,360 190,410 205,445 L182,450 C170,410 176,350 178,300Z" fill="#3a2520"/><path d="M410,300 C414,360 410,410 395,445 L418,450 C430,410 424,350 422,300Z" fill="#241612"/>'
    s += '<path d="M232,232 C260,240 300,244 340,238" stroke="#22140f" stroke-width="3" fill="none"/>'
    s += '<circle cx="200" cy="350" r="5" fill="#c8a14a"/><circle cx="400" cy="350" r="5" fill="#c8a14a"/>'
    s += brows(col='#2b1b16', thick=5, y=272, gap=45, tilt=1)
    s += eyes(iris='#4a3426', female=True, gap=45, y=304)
    s += nose(shade=shade, l=46, y=305)
    s += mouth(y=396, col='#a3474a', w=27, full=True, smile=0)
    return frame(s, '#4d5a52', '#151b18', 'Lucie Marková')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [('viktor-lansky', viktor), ('klara-lanska', klara), ('daniel-kovar', daniel),
                     ('richard-holan', holan), ('lucie-markova', lucie)]:
        open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(fn())
    print('ok')
