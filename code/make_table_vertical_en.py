import json, math
d=json.load(open('../data/particles_en.json'))
FONT="DejaVu Sans"; MONO="DejaVu Sans Mono"
W,H = 1800, 2700
M = 90
FMIN_E, FMAX = -34, 26
AY_TOP, AY_BOT = 380, H-160
AXIS_X = W/2
def y_of(f):
    e = FMIN_E if f<=0 else math.log10(f)
    e=max(FMIN_E,min(FMAX,e))
    return AY_BOT - (e-FMIN_E)/(FMAX-FMIN_E)*(AY_BOT-AY_TOP)
fc={'strong':'#ff5c5c','weak':'#ff9d3c','em':'#ffe14d','mass':'#b07bff',
 'gravity':'#4fb6ff','dark_m':'#3fd9a0','dark_e':'#5d6cff'}
fn={'strong':'Strong','weak':'Weak','em':'Electromagnetic','mass':'Mass-giving',
 'gravity':'Gravity','dark_m':'Dark matter','dark_e':'Dark energy'}
def esc(t): return str(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def supnum(e,size): return f'<tspan font-size="{int(size*0.62)}" dy="{-size*0.38:.0f}">{e}</tspan>'
def p10(e,size): return f'10{supnum(e,size)}'
def sci_plain(f):
    if f<=0: return '0'
    e=math.floor(math.log10(f)); m=f/10**e; return f'{m:.1f}e{e}'

s=[]
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
s.append('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0e16"/><stop offset="1" stop-color="#0d1320"/></linearGradient>
<linearGradient id="spec" x1="0" y1="1" x2="0" y2="0">
 <stop offset="0" stop-color="#5d6cff"/><stop offset="0.25" stop-color="#4fb6ff"/><stop offset="0.45" stop-color="#3fd9a0"/>
 <stop offset="0.62" stop-color="#ffe14d"/><stop offset="0.82" stop-color="#ff9d3c"/><stop offset="1" stop-color="#ff5c5c"/></linearGradient>
<radialGradient id="vig" cx="0.5" cy="0.4" r="0.85"><stop offset="0.5" stop-color="#b07bff" stop-opacity="0.06"/><stop offset="1" stop-color="#b07bff" stop-opacity="0"/></radialGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>')

# title
s.append(f'<text x="{W/2}" y="120" text-anchor="middle" font-size="56" font-weight="700" fill="#e8edf5" letter-spacing="2">The Energon &amp; Masson</text>')
s.append(f'<text x="{W/2}" y="180" text-anchor="middle" font-size="44" font-weight="700" fill="#e8edf5" letter-spacing="6">Periodic Tables</text>')
s.append(f'<text x="{W/2}" y="232" text-anchor="middle" font-size="26" fill="#ffe14d" font-family="{MONO}">E = h&#402; = mc&#178;  &#8658;  &#402; = mc&#178;/h</text>')
s.append(f'<text x="{W/2}" y="278" text-anchor="middle" font-size="22" fill="#7e8ba3">A single frequency axis for forces (left) and matter (right)</text>')

# axis
s.append(f'<rect x="{AXIS_X-5}" y="{AY_TOP}" width="10" height="{AY_BOT-AY_TOP}" rx="5" fill="url(#spec)" filter="url(#glow)"/>')
for e in range(FMIN_E,FMAX+1,6):
    gy=y_of(10**e if e>FMIN_E else 0)
    s.append(f'<line x1="{M}" y1="{gy:.0f}" x2="{W-M}" y2="{gy:.0f}" stroke="#161f2e" stroke-width="1"/>')
    s.append(f'<text x="{AXIS_X+22:.0f}" y="{gy+8:.0f}" font-size="21" fill="#5a6680" font-family="{MONO}">{p10(e,21)}</text>')
s.append(f'<text x="{AXIS_X}" y="{AY_TOP-52:.0f}" text-anchor="middle" font-size="19" fill="#ff7a6b" font-weight="600">&#9650; High frequency &#183; high energy &#183; short range (nuclear scale)</text>')
s.append(f'<text x="{AXIS_X}" y="{AY_BOT+46:.0f}" text-anchor="middle" font-size="19" fill="#6675c8" font-weight="600">&#9660; Low frequency &#183; low energy &#183; long range (cosmic scale)</text>')
s.append(f'<text x="{AXIS_X+22:.0f}" y="{AY_BOT+24:.0f}" font-size="17" fill="#7e8ba3">&#402; (Hz)</text>')

def declutter(ys, minsep, lo, hi):
    order=sorted(range(len(ys)), key=lambda i:ys[i])
    adj=[None]*len(ys); prev=-1e9
    for i in order:
        v=max(ys[i], prev+minsep); adj[i]=v; prev=v
    over=adj[order[-1]]-hi
    if over>0:
        for i in range(len(adj)): adj[i]-=over
    for i in range(len(adj)): adj[i]=max(adj[i],lo)
    return adj

# ENERGON left
energ=sorted(d['energons'],key=lambda z:z['freq'])
cw,ch=320,108
exr=AXIS_X-150; ex=exr-cw
des=[y_of(e['freq']) for e in energ]
adjY=declutter(des, ch+10, AY_TOP+ch/2-30, AY_BOT-ch/2)
for k,e in enumerate(energ):
    ny=y_of(e['freq']); cy=adjY[k]; col=fc[e['force']]; cytop=cy-ch/2
    dash=' stroke-dasharray="7 5"' if e['status']!='observed' else ''
    s.append(f'<path d="M {AXIS_X-6:.0f} {ny:.0f} L {exr+18:.0f} {ny:.0f} L {exr:.0f} {cy:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.5"/>')
    s.append(f'<circle cx="{AXIS_X:.0f}" cy="{ny:.0f}" r="6" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<rect x="{ex:.0f}" y="{cytop:.0f}" width="{cw}" height="{ch}" rx="13" fill="#111722" stroke="{col}" stroke-width="2"{dash}/>')
    s.append(f'<rect x="{exr-6:.0f}" y="{cytop:.0f}" width="6" height="{ch}" rx="3" fill="{col}"/>')
    s.append(f'<text x="{ex+20:.0f}" y="{cytop+50:.0f}" font-size="34" font-weight="700" fill="{col}" font-family="{MONO}">{esc(e["sym"])}</text>')
    s.append(f'<text x="{ex+96:.0f}" y="{cytop+38:.0f}" font-size="23" font-weight="600" fill="#e8edf5">{esc(e["name"])}</text>')
    s.append(f'<text x="{ex+96:.0f}" y="{cytop+64:.0f}" font-size="16" fill="#9aa6bd">{esc(fn[e["force"]])} &#183; {esc(e["frange"])}</text>')
    s.append(f'<text x="{ex+20:.0f}" y="{cytop+92:.0f}" font-size="15" fill="#7e8ba3">{esc(e["sig"])} &#183; {esc(e["status"])}</text>')
s.append(f'<text x="{M}" y="{AY_TOP-22:.0f}" font-size="22" font-weight="700" fill="#b07bff">&#9664; ENERGON (forces)</text>')

# MASSON right
mass=sorted(d['massons'],key=lambda z:z['freq'])
mw,mh=320,98
mx=AXIS_X+150; mxr=mx+mw
gen={1:'I',2:'II',3:'III'}
desM=[y_of(m['freq']) for m in mass]
adjYM=declutter(desM, mh+8, AY_TOP+mh/2-30, AY_BOT-mh/2)
for k,m in enumerate(mass):
    ny=y_of(m['freq']); cy=adjYM[k]; col='#ff7a59' if m['kind']=='quark' else '#5ec8ff'; cytop=cy-mh/2
    s.append(f'<path d="M {AXIS_X+6:.0f} {ny:.0f} L {mx-18:.0f} {ny:.0f} L {mx:.0f} {cy:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.5"/>')
    s.append(f'<circle cx="{AXIS_X:.0f}" cy="{ny:.0f}" r="5" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<rect x="{mx:.0f}" y="{cytop:.0f}" width="{mw}" height="{mh}" rx="13" fill="#111722" stroke="{col}" stroke-width="2"/>')
    s.append(f'<rect x="{mx:.0f}" y="{cytop:.0f}" width="6" height="{mh}" rx="3" fill="{col}"/>')
    kindlabel='Quark' if m['kind']=='quark' else 'Lepton'
    s.append(f'<text x="{mx+22:.0f}" y="{cytop+50:.0f}" font-size="32" font-weight="700" fill="{col}" font-family="{MONO}">{esc(m["sym"])}</text>')
    s.append(f'<text x="{mx+92:.0f}" y="{cytop+36:.0f}" font-size="21" font-weight="600" fill="#e8edf5">{esc(m["name"])}</text>')
    s.append(f'<text x="{mx+92:.0f}" y="{cytop+60:.0f}" font-size="15" fill="#9aa6bd">{esc(m["mass"])} &#183; Gen {gen[m["gen"]]} &#183; {kindlabel}</text>')
    s.append(f'<text x="{mx+22:.0f}" y="{cytop+86:.0f}" font-size="15" fill="{col}" font-family="{MONO}">&#402; &#8776; {sci_plain(m["freq"])} Hz</text>')
s.append(f'<text x="{W-M}" y="{AY_TOP-22:.0f}" text-anchor="end" font-size="22" font-weight="700" fill="#ff7a59">MASSON (matter) &#9654;</text>')

# footer
s.append(f'<text x="{W/2}" y="{H-58}" text-anchor="middle" font-size="17" fill="#7e8ba3">Solid = observed particles　Dashed = theoretical predictions　Data: PDG 2024 &#183; CODATA</text>')
s.append(f'<text x="{W/2}" y="{H-32}" text-anchor="middle" font-size="15" fill="#5a6680" font-family="{MONO}">Kaisheng Li &#183; Longji Li　EQT　|　frequency &#183; density &#183; gradient &#183; condensation &#183; co-evolution</text>')
s.append('</svg>')
open('../figures/table_vertical_6x9_en.svg','w').write('\n'.join(s))
print("english vertical svg written")
