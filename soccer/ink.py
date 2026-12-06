import sys, json, os, subprocess, html
sys.path.insert(0,'/root/soccer')
import numpy as np
from PIL import Image
from lib import fontcss, FAM
FAM.update({'permanent-marker':'Permanent Marker','caveat-brush':'Caveat Brush','rock-salt':'Rock Salt'})
INK=(26,24,24); CREAM=(246,238,218)
def cut(src, mode='light'):
    a=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,1)
    lum=a.mean(2)
    neutral=(sat<0.16)|(mx<90)|((mx-mn)<28)
    alpha=np.where(neutral, np.clip((243-lum)/50,0,1), np.clip((246-mn)/30,0,1))
    rgb=a.copy()
    ink=np.array(INK if mode=='light' else CREAM,np.float32)
    rgb[neutral]=ink
    out=np.dstack([rgb,alpha*255]).astype(np.uint8)
    return Image.fromarray(out,'RGBA')
def compose(key, mode, name='MIA', num='7', out=None, maxw=4050, maxh=4250, top=330, font='Permanent Marker', size=430, textcol=None):
    art=cut(f'/root/soccer/ink/{key}.png',mode); art=art.crop(art.getbbox())
    sc=min(maxw/art.width, maxh/art.height); art=art.resize((round(art.width*sc),round(art.height*sc)),Image.LANCZOS)
    tmp=f'/root/soccer/ink/_{key}_{mode}_art.png'; art.save(tmp)
    x=(4500-art.width)//2; ty=top+art.height+size*0.95+60
    col=textcol or ('#1a1818' if mode=='light' else '#f6eeda')
    page=f'''<!doctype html><html><head><meta charset="utf-8"><style>{fontcss()} html,body{{margin:0;background:transparent}} svg{{display:block;width:100vw;height:auto}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 4500 5400"><image href="file://{tmp}" x="{x}" y="{top}" width="{art.width}" height="{art.height}"/>
<text x="2250" y="{ty}" font-family="'{font}'" font-size="{size}" fill="{col}" text-anchor="middle" letter-spacing="14" data-fit="3600" data-max="{size}">{html.escape(f"{name.upper()}  ·  #{num}")}</text></svg>
<script>(async()=>{{await document.fonts.ready; for(const f of document.fonts){{try{{await f.load()}}catch(e){{}}}} document.querySelectorAll('[data-fit]').forEach(t=>{{const W=+t.dataset.fit,mx=+t.dataset.max;t.setAttribute('font-size',mx);const w=t.getComputedTextLength();if(w>W)t.setAttribute('font-size',mx*W/w);}}); const im=document.querySelector('image'); await im.decode?.().catch(()=>{{}}); document.body.setAttribute('data-ready','1');}})();</script></body></html>'''
    h=f'/root/soccer/ink/_{key}_{mode}.html'; open(h,'w').write(page)
    out=out or f'/root/soccer/out/soccer_ink_{key}_{mode}.png'
    subprocess.run(['node','render.mjs',json.dumps([{'html':h,'out':out,'w':4500}])],cwd='/root/soccer',check=True)
    im=Image.open(out).convert('RGBA'); a=np.array(im); a[...,3]=np.where(a[...,3]>=128,255,0).astype(np.uint8); im=Image.fromarray(a,'RGBA'); im.save(out,optimize=True)
    return out,im.getbbox()
def preview(paths_bg, out):
    tiles=[]
    for p,bg in paths_bg:
        im=Image.open(p); b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); tiles.append(b.convert('RGB').resize((750,900)))
    sh=Image.new('RGB',(750*len(tiles),900)); [sh.paste(t,(i*750,0)) for i,t in enumerate(tiles)]; sh.save(out,quality=90)
if __name__=='__main__':
    S={'heartball':('MIA','7'),'gameday':('AVA','11'),'bowball':('ELLA','7'),'dad':('MAX','9')}
    pv=[]
    for k,(n,u) in S.items():
        o,bb=compose(k,'light',n,u); print(k,'light',bb,os.path.getsize(o)//1024,'KB'); pv.append((o,'#f3ecdc' if k!='bowball' else '#f6d9d5'))
    for k in ('heartball','dad'):
        n,u=S[k]; o,bb=compose(k,'dark',n,u); print(k,'dark',bb); pv.append((o,'#26282c'))
    preview(pv[:3],'/root/soccer/out/ink_pv0.jpg'); preview(pv[3:],'/root/soccer/out/ink_pv1.jpg')
