import json, math
d=json.load(open('../data/particles_cn.json'))
FONT="Noto Sans CJK SC"; MONO="Noto Sans Mono CJK SC"
W,H = 2400, 1520
FMIN_E, FMAX = -34, 26
AXX0, AXX1 = 200, W-150
def x_of(f):
    e = FMIN_E if f<=0 else math.log10(f)
    e=max(FMIN_E,min(FMAX,e))
    return AXX0 + (e-FMIN_E)/(FMAX-FMIN_E)*(AXX1-AXX0)
AXIS_Y=H/2
fc={'strong':'#ff5c5c','weak':'#ff9d3c','em':'#ffe14d','mass':'#b07bff',
 'gravity':'#4fb6ff','dark_m':'#3fd9a0','dark_e':'#5d6cff'}
fn={'strong':'强力','weak':'弱力','em':'电磁力','mass':'质量生成',
 'gravity':'引力','dark_m':'暗物质','dark_e':'暗能量'}
def sci_plain(f):
    if f<=0: return '0'
    e=math.floor(math.log10(f)); m=f/10**e
    return f'{m:.1f}e{e}'
def esc(t): return str(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
# pow text -> svg tspans;  inp like "10^20" pieces handled by caller
def p10(e, size):
    return f'10<tspan font-size="{int(size*0.62)}" dy="{-size*0.38:.0f}">{e}</tspan>'
def sci_t(f, size, tail=''):
    if f<=0: return '0'
    e=math.floor(math.log10(f)); m=f/10**e
    return f'{m:.1f}×10<tspan font-size="{int(size*0.62)}" dy="{-size*0.38:.0f}">{e}</tspan><tspan dy="{size*0.38:.0f}">{tail}</tspan>' 
# frange strings contain unicode supers; convert them to ascii-with-tspan by parsing exponents
SUP={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'}
def frange_t(text, size):
    out=''; i=0
    while i<len(text):
        ch=text[i]
        if ch in SUP:
            exp=''
            while i<len(text) and text[i] in SUP:
                exp+=SUP[text[i]]; i+=1
            nxt=text[i] if i<len(text) else ""
            out+=f'<tspan font-size="{int(size*0.64)}" dy="{-size*0.38:.0f}">{exp}</tspan><tspan dy="{size*0.38:.0f}"> </tspan>'
        else:
            out+=esc(ch); i+=1
    return out

s=[]
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
s.append('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0e16"/><stop offset="1" stop-color="#0d1320"/></linearGradient>
<linearGradient id="spec" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#5d6cff"/><stop offset="0.25" stop-color="#4fb6ff"/><stop offset="0.45" stop-color="#3fd9a0"/>
 <stop offset="0.62" stop-color="#ffe14d"/><stop offset="0.82" stop-color="#ff9d3c"/><stop offset="1" stop-color="#ff5c5c"/></linearGradient>
<radialGradient id="vig" cx="0.5" cy="0.42" r="0.8"><stop offset="0.5" stop-color="#b07bff" stop-opacity="0.07"/><stop offset="1" stop-color="#b07bff" stop-opacity="0"/></radialGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>')
s.append(f'<text x="{W/2}" y="92" text-anchor="middle" font-size="58" font-weight="900" fill="#e8edf5" letter-spacing="8">能量子 · 质量子周期表</text>')
s.append(f'<text x="{W/2}" y="138" text-anchor="middle" font-size="25" fill="#7e8ba3">以频率为统一坐标，组织传力玻色子与有质量费米子的全谱图景</text>')
s.append(f'<text x="{W/2}" y="178" text-anchor="middle" font-size="26" fill="#ffe14d" font-family="{MONO}" letter-spacing="2">E = hƒ = mc²    =>    ƒ = mc²/h</text>')
s.append(f'<rect x="{AXX0}" y="{AXIS_Y-5}" width="{AXX1-AXX0}" height="10" rx="5" fill="url(#spec)" filter="url(#glow)"/>')
for e in range(FMIN_E,FMAX+1,6):
    gx=x_of(10**e if e>FMIN_E else 0)
    s.append(f'<line x1="{gx:.0f}" y1="210" x2="{gx:.0f}" y2="{H-94}" stroke="#1a2435" stroke-width="1"/>')
    s.append(f'<text x="{gx:.0f}" y="{H-58}" text-anchor="middle" font-size="22" fill="#5a6680" font-family="{MONO}">{p10(e,22)}</text>')
s.append(f'<text x="{W/2}" y="{H-22}" text-anchor="middle" font-size="22" fill="#7e8ba3" letter-spacing="3">频率 / 等效频率  ƒ (Hz)   →   高频 · 高能 · 短程</text>')
s.append(f'<text x="{AXX0-12}" y="{H-22}" text-anchor="end" font-size="20" fill="#6675c8">← 低频 · 长程</text>')
s.append(f'<text x="{AXX0+8}" y="234" font-size="19" fill="#6675c8">宇宙尺度</text>')
s.append(f'<text x="{x_of(2e22):.0f}" y="234" text-anchor="middle" font-size="19" fill="#ff7a6b">核 · 粒子尺度</text>')

def declutter(nodes, minsep):
    # nodes: list of desired x; returns adjusted x preserving order, spreading to satisfy minsep
    xs=sorted(range(len(nodes)), key=lambda i:nodes[i])
    adj=[None]*len(nodes); prev=-1e9
    for idx in xs:
        x=max(nodes[idx], prev+minsep); adj[idx]=x; prev=x
    # clamp right; if overflow shift block left
    over=adj[xs[-1]]-(AXX1-minsep/2)
    if over>0:
        for i in range(len(adj)): adj[i]-=over
    return adj

# ENERGON above (2 rows by force-grouping but place by freq)
energ=sorted(d['energons'],key=lambda z:z['freq'])
cw,ch=252,150; gapTop=AXIS_Y-74
rowsE=[gapTop-ch, gapTop-2*ch-26]
# assign rows greedily
placedE=[]; rowOf=[]
for e in energ:
    nx=x_of(e['freq']); r=0
    for (px,pr) in placedE:
        if abs(px-nx)<cw+18 and pr==0: r=1
    placedE.append((nx,r)); rowOf.append(r)
# declutter per row
for r in (0,1):
    idxs=[i for i,rr in enumerate(rowOf) if rr==r]
    des=[x_of(energ[i]['freq']) for i in idxs]
    adj=declutter([max(min(x,AXX1-cw/2),AXX0+cw/2) for x in des], cw+18)
    for j,i in enumerate(idxs): energ[i]['_cx']=adj[j]
for e in energ:
    nx=x_of(e['freq']); col=fc[e['force']]; r=rowOf[energ.index(e)] if False else None
# need row mapping again
for k,e in enumerate(energ):
    r=rowOf[k]; top=rowsE[r]; nx=x_of(e['freq']); cx=e['_cx']; col=fc[e['force']]
    dash=' stroke-dasharray="7 5"' if e['status']!='已知' else ''
    s.append(f'<path d="M {nx:.0f} {AXIS_Y-7} L {nx:.0f} {top+ch+12:.0f} L {cx:.0f} {top+ch:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.45"/>')
    s.append(f'<rect x="{cx-cw/2:.0f}" y="{top:.0f}" width="{cw}" height="{ch}" rx="14" fill="#111722" stroke="{col}" stroke-width="2"{dash}/>')
    s.append(f'<rect x="{cx-cw/2:.0f}" y="{top:.0f}" width="6" height="{ch}" rx="3" fill="{col}"/>')
    s.append(f'<circle cx="{nx:.0f}" cy="{AXIS_Y:.0f}" r="7" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<text x="{cx+cw/2-14:.0f}" y="{top+27:.0f}" text-anchor="end" font-size="15" fill="#7e8ba3" font-family="{MONO}">{esc(e["status"])}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+54:.0f}" text-anchor="middle" font-size="34" font-weight="700" fill="{col}" font-family="{MONO}">{esc(e["sym"])}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+82:.0f}" text-anchor="middle" font-size="21" font-weight="600" fill="#e8edf5">{esc(e["name"])}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+106:.0f}" text-anchor="middle" font-size="15" fill="#9aa6bd">{esc(fn[e["force"]])} · {frange_t(e["frange"],15)}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+128:.0f}" text-anchor="middle" font-size="14" fill="#7e8ba3">{esc(e["sig"])}</text>')
s.append(f'<text x="{AXX0}" y="{rowsE[1]-18:.0f}" font-size="25" font-weight="700" fill="#b07bff" letter-spacing="2">能量子 ENERGON · 传力玻色子（能量由频率决定）</text>')

# MASSON below: 3 rows, greedy by freq, then declutter per row
mass=sorted(d['massons'],key=lambda z:z['freq'])
mw,mh=184,128; mtop=AXIS_Y+72
rowsM=[mtop, mtop+mh+22, mtop+2*(mh+22)]
gen={1:'第一代',2:'第二代',3:'第三代'}
placedM=[]; rowM=[]
for m in mass:
    nx=x_of(m['freq']); r=0
    while r<2 and any(abs(px-nx)<mw+14 and pr==r for px,pr in placedM): r+=1
    placedM.append((nx,r)); rowM.append(r)
for r in (0,1,2):
    idxs=[i for i,rr in enumerate(rowM) if rr==r]
    des=[max(min(x_of(mass[i]['freq']),AXX1-mw/2),AXX0+mw/2) for i in idxs]
    adj=declutter(des, mw+14)
    for j,i in enumerate(idxs): mass[i]['_cx']=adj[j]
for k,m in enumerate(mass):
    r=rowM[k]; top=rowsM[r]; nx=x_of(m['freq']); cx=m['_cx']
    col='#ff7a59' if m['kind']=='quark' else '#5ec8ff'
    s.append(f'<path d="M {nx:.0f} {AXIS_Y+7} L {nx:.0f} {top-14:.0f} L {cx:.0f} {top:.0f}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.45"/>')
    s.append(f'<circle cx="{nx:.0f}" cy="{AXIS_Y:.0f}" r="6" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<rect x="{cx-mw/2:.0f}" y="{top:.0f}" width="{mw}" height="{mh}" rx="12" fill="#111722" stroke="{col}" stroke-width="2"/>')
    s.append(f'<rect x="{cx-mw/2:.0f}" y="{top:.0f}" width="5" height="{mh}" rx="2.5" fill="{col}"/>')
    s.append(f'<text x="{cx+mw/2-12:.0f}" y="{top+24:.0f}" text-anchor="end" font-size="14" fill="#7e8ba3" font-family="{MONO}">{"夸克" if m["kind"]=="quark" else "轻子"}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+50:.0f}" text-anchor="middle" font-size="32" font-weight="700" fill="{col}" font-family="{MONO}">{esc(m["sym"])}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+74:.0f}" text-anchor="middle" font-size="18" font-weight="600" fill="#e8edf5">{esc(m["name"])} · {esc(gen[m["gen"]])}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+95:.0f}" text-anchor="middle" font-size="15" fill="#9aa6bd">{frange_t(m["mass"],15)}</text>')
    s.append(f'<text x="{cx:.0f}" y="{top+115:.0f}" text-anchor="middle" font-size="16" fill="{col}" font-family="{MONO}">ƒ ≈ {sci_plain(m["freq"])} Hz</text>')
s.append(f'<text x="{AXX0}" y="{rowsM[2]+mh+40:.0f}" font-size="25" font-weight="700" fill="#ff7a59" letter-spacing="2">质量子 MASSON · 有质量费米子（ƒ=mc²/h 换算）</text>')
s.append(f'<text x="{W-150}" y="206" text-anchor="end" font-size="18" fill="#8b97ae">实线 = 已知粒子    虚线 = 理论预测    数据：PDG 2024 · CODATA</text>')
s.append('</svg>')
open('../figures/table_landscape_cn.svg','w').write('\n'.join(s))
print("ok")
