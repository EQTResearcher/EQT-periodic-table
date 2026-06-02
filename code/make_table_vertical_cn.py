import json, math
d=json.load(open('../data/particles_cn.json'))
FONT="Noto Sans CJK SC"; MONO="Noto Sans Mono CJK SC"
# 6x9 inch @ 300dpi = 1800 x 2700, with safe margins
W,H = 1800, 2700
M = 90                       # outer margin
# vertical frequency axis: low freq bottom -> high freq top
FMIN_E, FMAX = -34, 26
AY_TOP, AY_BOT = 360, H-150  # y pixels (top=high freq, bottom=low freq)
AXIS_X = W/2                 # central vertical axis
def y_of(f):
    e = FMIN_E if f<=0 else math.log10(f)
    e=max(FMIN_E,min(FMAX,e))
    # high freq -> top (small y)
    return AY_BOT - (e-FMIN_E)/(FMAX-FMIN_E)*(AY_BOT-AY_TOP)
fc={'strong':'#ff5c5c','weak':'#ff9d3c','em':'#ffe14d','mass':'#b07bff',
 'gravity':'#4fb6ff','dark_m':'#3fd9a0','dark_e':'#5d6cff'}
fn={'strong':'强力','weak':'弱力','em':'电磁力','mass':'质量生成',
 'gravity':'引力','dark_m':'暗物质','dark_e':'暗能量'}
def esc(t): return str(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def supnum(e,size):
    return f'<tspan font-size="{int(size*0.62)}" dy="{-size*0.38:.0f}">{e}</tspan>'
def p10(e,size): return f'10{supnum(e,size)}'
def sci_plain(f):
    if f<=0: return '0'
    e=math.floor(math.log10(f)); m=f/10**e; return f'{m:.1f}e{e}'
SUP={'\u2070':'0','\u00b9':'1','\u00b2':'2','\u00b3':'3','\u2074':'4','\u2075':'5','\u2076':'6','\u2077':'7','\u2078':'8','\u2079':'9','\u207b':'-'}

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

# ---- title block ----
s.append(f'<text x="{W/2}" y="130" text-anchor="middle" font-size="62" font-weight="900" fill="#e8edf5" letter-spacing="6">能量子 · 质量子</text>')
s.append(f'<text x="{W/2}" y="200" text-anchor="middle" font-size="46" font-weight="900" fill="#e8edf5" letter-spacing="14">周期表</text>')
s.append(f'<text x="{W/2}" y="250" text-anchor="middle" font-size="26" fill="#ffe14d" font-family="{MONO}" letter-spacing="1">E = hƒ = mc²  =>  ƒ = mc²/h</text>')
s.append(f'<text x="{W/2}" y="298" text-anchor="middle" font-size="22" fill="#7e8ba3">以频率为统一坐标 · 力（左）与物质（右）同轴排列</text>')

# ---- vertical spectrum axis ----
s.append(f'<rect x="{AXIS_X-5}" y="{AY_TOP}" width="10" height="{AY_BOT-AY_TOP}" rx="5" fill="url(#spec)" filter="url(#glow)"/>')
# gridlines + labels every 6 decades
for e in range(FMIN_E,FMAX+1,6):
    gy=y_of(10**e if e>FMIN_E else 0)
    s.append(f'<line x1="{M}" y1="{gy:.0f}" x2="{W-M}" y2="{gy:.0f}" stroke="#161f2e" stroke-width="1"/>')
    s.append(f'<text x="{AXIS_X+22:.0f}" y="{gy+8:.0f}" font-size="21" fill="#5a6680" font-family="{MONO}">{p10(e,21)}</text>')
# axis end captions
s.append(f'<text x="{AXIS_X}" y="{AY_TOP-22:.0f}" text-anchor="middle" font-size="22" fill="#ff7a6b" font-weight="600">▲ 高频 · 高能 · 短程（核/粒子尺度）</text>')
s.append(f'<text x="{AXIS_X}" y="{AY_BOT+44:.0f}" text-anchor="middle" font-size="22" fill="#6675c8" font-weight="600">▼ 低频 · 低能 · 长程（宇宙尺度）</text>')
s.append(f'<text x="{AXIS_X+22:.0f}" y="{AY_BOT+44:.0f}" font-size="19" fill="#7e8ba3">频率 ƒ (Hz)</text>')

# ---- declutter helper (vertical) ----
def declutter(ys, minsep, lo, hi):
    order=sorted(range(len(ys)), key=lambda i:ys[i])
    adj=[None]*len(ys); prev=-1e9
    for i in order:
        v=max(ys[i], prev+minsep); adj[i]=v; prev=v
    over=adj[order[-1]]-(hi)
    if over>0:
        for i in range(len(adj)): adj[i]-=over
    for i in range(len(adj)): adj[i]=max(adj[i],lo)
    return adj

# ============ ENERGON on LEFT ============
energ=sorted(d['energons'],key=lambda z:z['freq'])
cw,ch=300,108
exr=AXIS_X-150        # card right edge (cards sit left of axis)
ex=exr-cw             # card left edge
des=[y_of(e['freq']) for e in energ]
adjY=declutter(des, ch+10, AY_TOP+ch/2-30, AY_BOT-ch/2)
for k,e in enumerate(energ):
    ny=y_of(e['freq']); cy=adjY[k]; col=fc[e['force']]
    cytop=cy-ch/2
    dash=' stroke-dasharray="7 5"' if e['status']!='已知' else ''
    # connector: node on axis -> card right-middle
    s.append(f'<path d="M {AXIS_X-6:.0f} {ny:.0f} L {exr+18:.0f} {ny:.0f} L {exr:.0f} {cy:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.5"/>')
    s.append(f'<circle cx="{AXIS_X:.0f}" cy="{ny:.0f}" r="6" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<rect x="{ex:.0f}" y="{cytop:.0f}" width="{cw}" height="{ch}" rx="13" fill="#111722" stroke="{col}" stroke-width="2"{dash}/>')
    s.append(f'<rect x="{exr-6:.0f}" y="{cytop:.0f}" width="6" height="{ch}" rx="3" fill="{col}"/>')
    s.append(f'<text x="{ex+22:.0f}" y="{cytop+50:.0f}" font-size="38" font-weight="700" fill="{col}" font-family="{MONO}">{esc(e["sym"])}</text>')
    s.append(f'<text x="{ex+92:.0f}" y="{cytop+40:.0f}" font-size="24" font-weight="600" fill="#e8edf5">{esc(e["name"])}</text>')
    s.append(f'<text x="{ex+92:.0f}" y="{cytop+68:.0f}" font-size="17" fill="#9aa6bd">{esc(fn[e["force"]])} · {esc(e["frange"])}</text>')
    s.append(f'<text x="{ex+22:.0f}" y="{cytop+96:.0f}" font-size="16" fill="#7e8ba3">{esc(e["sig"])} · {esc(e["status"])}</text>')
s.append(f'<text x="{M}" y="{AY_TOP-22:.0f}" font-size="23" font-weight="700" fill="#b07bff" letter-spacing="1">◀ 能量子 ENERGON（力）</text>')

# ============ MASSON on RIGHT ============
mass=sorted(d['massons'],key=lambda z:z['freq'])
mw,mh=300,98
mx=AXIS_X+150         # card left edge (cards sit right of axis)
mxr=mx+mw
gen={1:'一',2:'二',3:'三'}
desM=[y_of(m['freq']) for m in mass]
adjYM=declutter(desM, mh+8, AY_TOP+mh/2-30, AY_BOT-mh/2)
for k,m in enumerate(mass):
    ny=y_of(m['freq']); cy=adjYM[k]; col='#ff7a59' if m['kind']=='quark' else '#5ec8ff'
    cytop=cy-mh/2
    s.append(f'<path d="M {AXIS_X+6:.0f} {ny:.0f} L {mx-18:.0f} {ny:.0f} L {mx:.0f} {cy:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.5"/>')
    s.append(f'<circle cx="{AXIS_X:.0f}" cy="{ny:.0f}" r="5" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<rect x="{mx:.0f}" y="{cytop:.0f}" width="{mw}" height="{mh}" rx="13" fill="#111722" stroke="{col}" stroke-width="2"/>')
    s.append(f'<rect x="{mx:.0f}" y="{cytop:.0f}" width="6" height="{mh}" rx="3" fill="{col}"/>')
    s.append(f'<text x="{mx+24:.0f}" y="{cytop+50:.0f}" font-size="36" font-weight="700" fill="{col}" font-family="{MONO}">{esc(m["sym"])}</text>')
    s.append(f'<text x="{mx+96:.0f}" y="{cytop+38:.0f}" font-size="22" font-weight="600" fill="#e8edf5">{esc(m["name"])}</text>')
    s.append(f'<text x="{mx+96:.0f}" y="{cytop+64:.0f}" font-size="16" fill="#9aa6bd">{esc(m["mass"])} · 第{gen[m["gen"]]}代</text>')
    s.append(f'<text x="{mx+24:.0f}" y="{cytop+90:.0f}" font-size="16" fill="{col}" font-family="{MONO}">ƒ ≈ {sci_plain(m["freq"])} Hz</text>')
s.append(f'<text x="{W-M}" y="{AY_TOP-22:.0f}" text-anchor="end" font-size="23" font-weight="700" fill="#ff7a59" letter-spacing="1">质量子 MASSON（物质）▶</text>')

# footer
s.append(f'<text x="{W/2}" y="{H-58}" text-anchor="middle" font-size="17" fill="#7e8ba3">实线 = 已知粒子　虚线 = 理论预测　数据：PDG 2024 · CODATA</text>')
s.append(f'<text x="{W/2}" y="{H-32}" text-anchor="middle" font-size="15" fill="#5a6680" font-family="{MONO}">李开生 · 李龙基　EQT　|　频率 · 密度 · 梯度 · 凝结 · 共演化</text>')
s.append('</svg>')
open('../figures/table_vertical_6x9_cn.svg','w').write('\n'.join(s))
print("vertical svg written")
