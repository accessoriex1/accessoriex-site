import math, glob, os, itertools, html
ROOT='/root/soccer'
FAM={'graduate':'Graduate','alfa-slab-one':'Alfa Slab One','bebas-neue':'Bebas Neue','anton':'Anton','yellowtail':'Yellowtail','jersey-25':'Jersey 25','oswald':'Oswald','playfair-display':'Playfair Display','dm-serif-display':'DM Serif Display','sacramento':'Sacramento','bowlby-one':'Bowlby One','archivo-black':'Archivo Black','league-gothic':'League Gothic','rye':'Rye','fraunces':'Fraunces','big-shoulders-display':'Big Shoulders Display','abril-fatface':'Abril Fatface','pacifico':'Pacifico','damion':'Damion','mrs-sheppards':'Mrs Sheppards','kaushan-script':'Kaushan Script','sonsie-one':'Sonsie One'}
def fontcss():
    out=[]
    for d,fam in FAM.items():
        for f in sorted(glob.glob(f'{ROOT}/node_modules/@fontsource/{d}/files/{d}-latin-*-*.woff2')):
            b=os.path.basename(f)[:-6].split('-'); w,st=b[-2],b[-1]
            if not w.isdigit(): continue
            out.append(f"@font-face{{font-family:'{fam}';src:url('file://{f}') format('woff2');font-weight:{w};font-style:{st};}}")
    return '\n'.join(out)

# ---------- soccer ball (projected truncated icosahedron) ----------
def _ball_geom(tiltx=-0.42, tilty=0.30, rotz=0.2):
    phi=(1+5**.5)/2
    V=[]
    for a in (-1,1):
        for b in (-phi,phi):
            V+= [(0,a,b),(a,b,0),(b,0,a)]
    def norm(p):
        l=math.sqrt(sum(c*c for c in p)); return tuple(c/l for c in p)
    V=[norm(v) for v in V]
    # rotate so V[0] -> +z
    def rot(p,ax,ang):
        x,y,z=p; c,s=math.cos(ang),math.sin(ang)
        if ax=='x': return (x,y*c-z*s,y*s+z*c)
        if ax=='y': return (x*c+z*s,y,-x*s+z*c)
        return (x*c-y*s,x*s+y*c,z)
    v0=V[0]
    ay=-math.atan2(v0[0],v0[2]); V=[rot(v,'y',ay) for v in V]
    v0=V[0]; ax=math.atan2(v0[1],v0[2]); V=[rot(v,'x',ax) for v in V]
    V=[rot(rot(rot(v,'z',rotz),'x',tiltx),'y',tilty) for v in V]
    def d(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
    emin=min(d(a,b) for a,b in itertools.combinations(V,2))
    nb={i:[j for j in range(12) if j!=i and abs(d(V[i],V[j])-emin)<1e-6] for i in range(12)}
    def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
    pents=[];edges=[]
    for i in range(12):
        pts=[norm(lerp(V[i],V[j],1/3)) for j in nb[i]]
        c=V[i]
        # order around c
        ref=pts[0]; 
        def ang(p):
            # basis
            u=norm(tuple(r-c_*sum(r_*c__ for r_,c__ in zip(ref,c)) for r,c_ in zip(ref,c)))
            w=(c[1]*u[2]-c[2]*u[1],c[2]*u[0]-c[0]*u[2],c[0]*u[1]-c[1]*u[0])
            return math.atan2(sum(a*b for a,b in zip(p,w)),sum(a*b for a,b in zip(p,u)))
        pts.sort(key=ang)
        pents.append((c,pts))
        for j in nb[i]:
            if i<j: edges.append((norm(lerp(V[i],V[j],1/3)),norm(lerp(V[i],V[j],2/3))))
    return pents,edges
def ball_symbol():
    pents,edges=_ball_geom()
    def pr(p):
        x,y,z=p
        if z<0:
            l=math.hypot(x,y) or 1; x,y=x/l,y/l
        return x,-y
    s=['<symbol id="ball" viewBox="-1.08 -1.08 2.16 2.16" overflow="visible"><defs><clipPath id="bc"><circle r="1"/></clipPath></defs>',
       '<circle r="1" fill="var(--ballbg)"/>','<g clip-path="url(#bc)">']
    for c,pts in pents:
        if c[2]>-0.3 and any(p[2]>0 for p in pts):
            s.append('<polygon points="%s" fill="var(--ballfg)" stroke="var(--ballfg)" stroke-width="0.03" stroke-linejoin="round"/>'%' '.join('%.4f,%.4f'%pr(p) for p in pts))
    for a,b in edges:
        if a[2]>0 or b[2]>0:
            (x1,y1),(x2,y2)=pr(a),pr(b)
            s.append(f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" stroke="var(--ballfg)" stroke-width="0.055" stroke-linecap="round"/>')
    s.append('</g><circle r="1" fill="none" stroke="var(--ballfg)" stroke-width="0.075"/></symbol>')
    return ''.join(s)
def ball(cx,cy,r,rot=0,fg=None,bg=None):
    st=''
    if fg: st+=f'--ballfg:{fg};'
    if bg: st+=f'--ballbg:{bg};'
    return f'<use href="#ball" x="{cx-r*1.08}" y="{cy-r*1.08}" width="{r*2.16}" height="{r*2.16}" transform="rotate({rot} {cx} {cy})" style="{st}"/>'
def star(cx,cy,r,fill,rot=-90,inner=0.42):
    pts=[]
    for i in range(10):
        a=math.radians(rot+i*36); rr=r if i%2==0 else r*inner
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
def T(txt,x,y,size,font,fill,anchor='middle',ls=0,weight=400,style='normal',stroke=None,sw=0,extra='',fit=None,maxsize=None,rot=0):
    a=f'x="{x}" y="{y}" font-size="{size}" font-family="\'{font}\'" font-weight="{weight}" font-style="{style}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}"'
    if stroke: a+=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke fill"'
    if fit: a+=f' data-fit="{fit}" data-max="{maxsize or size}"'
    if rot: a+=f' transform="rotate({rot} {x} {y})"'
    return f'<text {a} {extra}>{html.escape(txt)}</text>'
def ARC(txt,cx,cy,r,size,font,fill,ls=0,weight=400,bottom=False,pid='a',stroke=None,sw=0,fit=None):
    if not bottom: d=f'M {cx-r},{cy} A {r} {r} 0 0 1 {cx+r},{cy}'
    else: d=f'M {cx-r},{cy} A {r} {r} 0 0 0 {cx+r},{cy}'
    st=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke fill"' if stroke else ''
    ft=f' data-fit="{fit}" data-max="{size}"' if fit else ''
    return (f'<path id="{pid}" d="{d}" fill="none"/><text font-size="{size}" font-family="\'{font}\'" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}" text-anchor="middle"{st}{ft}>'
            f'<textPath href="#{pid}" startOffset="50%">{html.escape(txt)}</textPath></text>')
def ribbon(cx,cy,w,h,fill,tail,fold):
    x0,x1=cx-w/2,cx+w/2; t=h*0.9; n=h*0.35; dy=h*0.22
    left=f'<path d="M {x0+h*0.5},{cy-h/2+dy} L {x0-t},{cy-h/2+dy} L {x0-t+n},{cy+dy} L {x0-t},{cy+h/2+dy} L {x0+h*0.5},{cy+h/2+dy} Z" fill="{tail}"/>'
    right=f'<path d="M {x1-h*0.5},{cy-h/2+dy} L {x1+t},{cy-h/2+dy} L {x1+t-n},{cy+dy} L {x1+t},{cy+h/2+dy} L {x1-h*0.5},{cy+h/2+dy} Z" fill="{tail}"/>'
    fl=f'<path d="M {x0},{cy+h/2} L {x0+h*0.5},{cy+h/2+dy} L {x0+h*0.5},{cy+h/2} Z" fill="{fold}"/><path d="M {x1},{cy+h/2} L {x1-h*0.5},{cy+h/2+dy} L {x1-h*0.5},{cy+h/2} Z" fill="{fold}"/>'
    return left+right+fl+f'<rect x="{x0}" y="{cy-h/2}" width="{w}" height="{h}" fill="{fill}"/>'
JS='''
async function go(){ await document.fonts.ready; for(const f of document.fonts){ try{await f.load()}catch(e){} } await document.fonts.ready;
 document.querySelectorAll('[data-fit]').forEach(t=>{ const W=parseFloat(t.dataset.fit), mx=parseFloat(t.dataset.max); let fs=parseFloat(t.getAttribute('font-size')); t.setAttribute('font-size',mx); let w=t.getComputedTextLength(); if(w>W){ t.setAttribute('font-size', mx*W/w); }});
 document.querySelectorAll('[data-ballchar]').forEach(t=>{ const i=parseInt(t.dataset.ballchar); const b=t.getExtentOfChar(i); const r=parseFloat(t.dataset.ballr)*b.height; const u=document.createElementNS('http://www.w3.org/2000/svg','use'); const cx=b.x+b.width/2, cy=b.y+b.height*parseFloat(t.dataset.bally||0.5); u.setAttribute('href','#ball'); u.setAttribute('x',cx-r*1.08);u.setAttribute('y',cy-r*1.08);u.setAttribute('width',r*2.16);u.setAttribute('height',r*2.16); u.setAttribute('transform','rotate(-12 '+cx+' '+cy+')'); t.parentNode.insertBefore(u,t.nextSibling); });
 document.body.setAttribute('data-ready','1'); }
go();
'''
def page(inner,th,bg='transparent'):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{fontcss()}
html,body{{margin:0;background:{bg};}} svg{{display:block;width:100vw;height:auto;--ballfg:{th['BALLFG']};--ballbg:{th['BALLBG']};}} text{{font-kerning:normal;}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 4500 5400">{ball_symbol()}{inner}</svg><script>{JS}</script></body></html>'''
