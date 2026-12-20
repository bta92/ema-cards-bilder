import re,glob,os,html
SRC='/home/claude/ema-cards-bilder/doenerdrache/desc/'
OUT='/home/claude/desc2/'
INK='#3b2a1a'; RED='#b02a20'
def grab(t,pat):
    m=re.search(pat,t,re.S); return m.group(1).strip() if m else ''
def parse(t):
    d={}
    d['title']=grab(t,r'font-size:22px;font-weight:bold;margin:12px 0 6px;">(.*?)</div>')
    d['intro']=grab(t,r'font-size:22px;[^>]*>.*?</div>\s*<div style="font-size:15px;">(.*?)</div>')
    for x in [' Ich habe das Set komplett zusammengesucht – perfekt fürs Binder.',' Du bekommst genau die abgebildeten Karten.',' Du bekommst alle Karten des Sets.']: d['intro']=d['intro'].replace(x,'')
    d['bilder']=grab(t,r'\(Bilder\)</td><td[^>]*>(.*?)</td>')
    d['cardsaver']='Cardsaver' in t
    d['hunger']=grab(t,r'<b>Noch Hunger\?</b>(.*?)</p>')
    return d
def hunger(h):
    items=re.findall(r'<b>(.*?)</b>',h)
    lst=', '.join('<b>%s</b>'%i for i in items[:-1])+(' und ' if len(items)>1 else '')+'<b>%s</b>'%items[-1]
    lst=lst.replace('<b>ex, Illustration Rares &amp; Pikachu</b> und <b>Classic Collection &amp; SIR</b>','<b>ex-Karten</b>, <b>Illustration Rares</b>, <b>Pikachu</b> und <b>Classic Collection</b>')
    return 'Weitere tolle Karten findest du in meinen anderen Anzeigen, zum Beispiel '+lst+'. Schau einfach, was ich sonst noch drin habe.'
def render(d):
    td='padding:6px 4px;vertical-align:top;'
    rows=[('🥩','Echtheit','100 % Original – keine Fakes, keine Proxys'),
          ('🥬','Zustand','Near Mint (NM)'),
          ('🧅','Sprache','Deutsch')]
    if 'offizielle Kartenbilder' in d['bilder']:
        rows.append(('🍅','Bilder',d['bilder']))
    rows.append(('🫓','Versand','Geht innerhalb von einem Tag raus. Jede Karte verschicke ich sorgfältig in Sleeve und Cardsaver.'))
    trs=''.join('<tr><td style="%swidth:30%%;">%s <b>%s</b></td><td style="%s">%s</td></tr>'%(td,ic,k,td,v) for ic,k,v in rows)
    return f'''<div style="max-width:780px;margin:0 auto;padding:14px;background:#f3ead7;background-image:repeating-linear-gradient(45deg,rgba(176,42,32,0.06) 0 2px,transparent 2px 22px),repeating-linear-gradient(-45deg,rgba(176,42,32,0.06) 0 2px,transparent 2px 22px);font-family:'Comic Sans MS','Chalkboard SE','Marker Felt','Segoe Print',cursive,sans-serif;color:{INK};line-height:1.5;">
  <div style="border:3px solid {INK};border-radius:18px 6px 20px 8px;background:#fffdf7;padding:20px 18px;box-shadow:4px 5px 0 {INK};">
    <div style="text-align:center;font-size:14px;letter-spacing:4px;color:{RED};font-weight:bold;">★ SPEISEKARTE ★</div>
    <div style="text-align:center;font-size:36px;font-weight:bold;margin:2px 0 10px;color:{RED};text-shadow:2px 2px 0 #f2b33d;">DÖNER DRACHE</div>
    <div style="padding-top:4px;">
      <div style="display:inline-block;background:{RED};color:#fff;padding:3px 12px;border-radius:10px 4px 10px 4px;font-weight:bold;font-size:15px;transform:rotate(-1.5deg);">🥙 HEUTE AUF DEM TELLER</div>
      <div style="font-size:22px;font-weight:bold;margin:12px 0 6px;">{d['title']}</div>
      <div style="font-size:15px;">{d['intro']}</div>
      <table style="width:100%;border-collapse:collapse;margin-top:12px;font-size:15px;">{trs}</table>
      <p style="margin:14px 0 0;font-size:15px;">🥙 <b>Noch Hunger?</b> {hunger(d['hunger'])}</p>
      <div style="margin-top:16px;text-align:center;font-size:15px;">Fragen? Schreib mir einfach – ich antworte meistens schnell. 🐉</div>
    </div>
  </div>
</div>
'''

SETS={
'E':('Alle 18 Illustration Rares aus Pokémon 30 Jahre (Deutsch), Nummer 129 bis 146.','129 Alola-Kokowei, 130 Lavados, 131 Lapras, 132 Arktos, 133 Zapdos, 134 Riffex, 135 Morpeko, 136 Driftlon, 137 Skelabra, 138 Wolwerock, 139 Alola-Mauzi, 140 Zurrokex, 141 Galar-Mauzi, 142 Monetigo, 143 Grandiras, 144 Mauzi, 145 Hisui-Zorua und 146 Famieps'),
'D':('Alle 12 ex-Karten aus Pokémon 30 Jahre (Deutsch), Nummer 015 bis 109.','015 Krokel ex, 021 Quajutsu ex, 053 Pikachu ex, 054 Pikachu ex, 064 Mewtu ex, 066 Mew ex, 070 Psiana ex, 071 Feelinara ex, 090 Gengar ex, 092 Nachtara ex, 102 Jirachi ex und 109 Brutalanda ex'),
'F':('Die drei legendären Vögel als Illustration Rare aus Pokémon 30 Jahre (Deutsch).','130 Lavados, 132 Arktos und 133 Zapdos'),
'G':('Drei Evoli-Entwicklungen als ex aus Pokémon 30 Jahre (Deutsch).','070 Psiana ex, 071 Feelinara ex und 092 Nachtara ex'),
'H':('Das legendäre Duo aus Pokémon 30 Jahre (Deutsch).','064 Mewtu ex und 066 Mew ex'),
'I':('Beide Pikachu ex aus Pokémon 30 Jahre (Deutsch).','053 Pikachu ex und 054 Pikachu ex'),
'T1':('Die drei legendären Vögel als Promo-Karten aus der Mega-Entwicklung-Promoserie (Deutsch).','MEP 096 Lavados, MEP 097 Arktos und MEP 098 Zapdos'),
'T2':('Alle acht Evoli-Entwicklungen als Holo aus Prismatische Entwicklungen (Deutsch).','005 Folipurba, 013 Flamara, 022 Aquana, 025 Glaziola, 029 Blitza, 033 Psiana, 040 Feelinara und 059 Nachtara'),
'T3':('Evoli mit den drei Original-Entwicklungen aus 151 (Deutsch), Nummer 133 bis 136.','133 Evoli, 134 Aquana, 135 Blitza und 136 Flamara'),
'T4':('Fünf legendäre Pokémon als Holo aus Celebrations – 25 Jahre Pokémon (Deutsch).','001 Ho-Oh, 002 Reshiram, 010 Zekrom, 015 Lunala und 022 Lugia'),
'T5':('Sechs ex-Karten aus Ewige Rivalen (Deutsch).','039 Klarins Ho-Oh ex, 069 Elevoltek ex, 081 Team Rockets Mewtu ex, 122 Team Rockets Iksbat ex, 139 Peppers Mastifioso ex und 145 Troys Metagross ex'),
'T6':('Acht legendäre Pokémon aus verschiedenen Sets (Deutsch).','Kyogre 026 Delta-Herrschaft, Xerneas 064 Mega-Entwicklung, Zacian 045 Fatale Flammen, Koraidon 119 Gewalten der Zeit, Dialga 135 Stürmische Funken, Zamazenta 146 Ewige Rivalen, Rayquaza 153 Erhabene Helden und Terapagos 178 Erhabene Helden'),
}
for f in sorted(glob.glob(SRC+'desc*.html')):
    d=parse(open(f).read())
    k=os.path.basename(f)[4:-5]
    if k in SETS: d['intro']=SETS[k][0]+'<br><b>Beinhaltet:</b> '+SETS[k][1]+'.'
    assert d['title'] and d['intro'] and d['bilder'] and d['hunger'], (f,d)
    open(OUT+os.path.basename(f),'w').write(render(d))
print('ok')
