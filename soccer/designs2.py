import sys, json, os
sys.path.insert(0,'/root/soccer')
from lib import *
import designs as D1
CREAM=D1.CREAM
D1.PAL.update({'jersey':('#1b2a49','#c9342c','#e2a52b'),'speed':('#15464b','#e8713a','#e2a52b'),'pennant':('#1e4636','#e2a52b','#c9482f'),'echo':('#20232c','#e9638f','#e2a52b')})
GRIT='''<defs><filter id="spk" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  14 0 0 0 -10.0"/></filter>
<filter id="spk2" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="3" seed="21" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  18 0 0 0 -12.6"/></filter>
<mask id="grit" maskUnits="userSpaceOnUse" x="0" y="0" width="4500" height="5400"><rect width="4500" height="5400" fill="#fff"/><rect width="4500" height="5400" fill="#000" filter="url(#spk)"/><rect width="4500" height="5400" fill="#000" filter="url(#spk2)"/></mask></defs>'''
def grit(s): return GRIT+f'<g mask="url(#grit)">{s}</g>'
def poss(n): return n.upper()+("'" if n.upper().endswith('S') else "'S")
def jersey(t,role='SOCCER MOM',name='MIA',num='7',**k):
    s=ARC(poss(name),2250,4300,3300,620,'Graduate',t['FG'],ls=110,pid='j1',stroke=t['FG'],sw=18,fit=4300)
    s+=star(700,1650,150,t['ACC2'])+star(3800,1650,150,t['ACC2'])+star(480,2150,90,t['ACC2'])+star(4020,2150,90,t['ACC2'])
    s+=D1.shadow(lambda c:T(str(num),2250,3560,2500,'Alfa Slab One',c,stroke=c,sw=80,fit=2700),60,60,t['FG'])
    s+=T(str(num),2250,3560,2500,'Alfa Slab One',t['ACC'],stroke=t['FG'],sw=80,fit=2700)
    s+=T(str(num),2250,3560,2500,'Alfa Slab One','none',stroke=CREAM,sw=18,fit=2700,extra='stroke-dasharray="0" opacity="0.95" transform="translate(2250 2700) scale(0.93) translate(-2250 -2700)"') if False else ''
    s+=ribbon(2250,2780,2900,560,t['FG'],t['ACC2'],t['ACC2'])
    s+=T(role,2250,2925,400,'Graduate',t['KN'],ls=70,fit=2600)
    s+=f'<rect x="900" y="3880" width="2700" height="26" fill="{t["FG"]}"/><rect x="1200" y="3950" width="2100" height="12" fill="{t["ACC2"]}"/>'
    s+=T('GAME DAY  ·  EVERY DAY',2250,4230,190,'Oswald',t['FG'],ls=110,weight=600)
    return grit(s)
def speed(t,role='MOM',name='MIA',num='7',**k):
    cols=[t['ACC2'],t['ACC'],'#c9342c']
    s=''
    for i,c in enumerate(cols):
        y=640+i*190; s+=f'<rect x="{360+i*260}" y="{y}" width="{2880-i*260}" height="130" rx="65" fill="{c}"/>'
    s+=ball(3560,880,450,-18)
    g='<g transform="translate(2250 2400) skewX(-10) translate(-2250 -2400)">'
    g+=T('SOCCER',2250+34,2500+34,1450,'Anton',t['ACC'],fit=3800,ls=20)+T('SOCCER',2250,2500,1450,'Anton',t['FG'],fit=3800,ls=20)
    g+=T(role,2250+34,3780+34,1450,'Anton',t['FG'],fit=3800,ls=60)+T(role,2250,3780,1450,'Anton',t['ACC'],fit=3800,ls=60)
    g+='</g>'
    s+=g
    s+=f'<rect x="520" y="4010" width="3400" height="22" fill="{t["FG"]}"/>'
    s+=T(D1.nn(name.upper(),num,'  ·  '),2250,4480,460,'Bebas Neue',t['FG'],ls=90,fit=3400)
    return grit(s)
def pennant(t,role='SOCCER MOM',name='MIA',num='7',**k):
    s=ARC(role,2250,4350,3300,640,'Alfa Slab One',t['FG'],ls=40,pid='p1',fit=4200)
    g='<g transform="translate(2330 2700) rotate(-7) scale(0.9) translate(-2250 -2700)">'
    g+=f'<polygon points="430,1880 430,3520 4150,2700" fill="{t["FG"]}"/>'
    g+=f'<polygon points="560,2080 560,3320 3560,2700" fill="none" stroke="{t["ACC"]}" stroke-width="22" stroke-dasharray="70 46"/>'
    g+=f'<rect x="330" y="1840" width="150" height="1720" fill="{t["ACC"]}"/>'
    g+=f'<path d="M 330,2000 L 60,1900 L 150,2070 L 40,2200 L 330,2180 Z" fill="{t["ACC2"]}"/><path d="M 330,3200 L 60,3120 L 150,3300 L 40,3420 L 330,3400 Z" fill="{t["ACC2"]}"/>'
    g+=ball(1120,2700,330,-12,fg=t['DK'],bg=CREAM)
    g+=T('GAME DAY',1540,2820,400,'Graduate',t['KN'],anchor='start',ls=30,stroke=t['KN'],sw=10,fit=1650)
    g+='</g>'
    s+=g
    s+=T(D1.nn(name.upper(),num,'  ·  '),2250,4420,520,'Graduate',t['FG'],ls=50,fit=3600)
    return grit(s)
def echo(t,role='SOCCER MOM',name='MIA',num='7',**k):
    s=''
    ys=[1180,1960,2740,3520]
    for i,y in enumerate(ys):
        if i==2:
            s+=T(role,2250+30,y+30,900,'Anton',t['FG'],fit=3900,ls=20)+T(role,2250,y,900,'Anton',t['ACC'],fit=3900,ls=20)
        else:
            s+=T(role,2250,y,900,'Anton','none',fit=3900,ls=20,stroke=t['FG'],sw=20)
    cx,cy=3620,3560
    s+=f'<g transform="rotate(12 {cx} {cy})"><circle cx="{cx}" cy="{cy}" r="520" fill="{t["ACC2"]}"/><circle cx="{cx}" cy="{cy}" r="450" fill="none" stroke="{t["DK"]}" stroke-width="18" stroke-dasharray="40 30"/>'+T(f'#{num}',cx,cy+150,470,'Jersey 25',t['DK'],fit=700)+'</g>'
    s+=ball(820,4000,250,-12)
    s+=T(f"{poss(name)} BIGGEST FAN",2350,4480,330,'Oswald',t['FG'],ls=80,weight=600,fit=3000)
    return grit(s)
D1.D.update({'jersey':jersey,'speed':speed,'pennant':pennant,'echo':echo})
S2={'jersey':dict(name='MIA',num='7'),'speed':dict(name='LEO',num='10'),'pennant':dict(name='AVA',num='11'),'echo':dict(name='NOAH',num='8')}
if __name__=='__main__':
    from PIL import Image
    jobs=[]
    for k in S2:
        jobs.append((k,'light','#f4efe2',f'/root/soccer/out/pv2_{k}_l.png',600,S2[k])); jobs.append((k,'dark','#2b2d31',f'/root/soccer/out/pv2_{k}_d.png',600,S2[k]))
    D1.render(jobs)
    ims=[Image.open(j[3]).convert('RGB') for j in jobs]
    for n in range(0,8,4):
        sh=Image.new('RGB',(2400,720)); [sh.paste(im,(i*600,0)) for i,im in enumerate(ims[n:n+4])]; sh.save(f'/root/soccer/out/sheet2_{n//4}.jpg',quality=90)
