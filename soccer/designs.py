import sys, json, subprocess, os
sys.path.insert(0,'/root/soccer')
from lib import *
CREAM='#f8f0dc'
PAL={ # ink, acc, acc2
 'varsity':('#1e4636','#e2a52b','#c9482f'),
 'script':('#1c2c52','#d4553a','#e2a52b'),
 'shield':('#1b2a49','#e2a52b','#c9342c'),
 'favorite':('#7b1e3c','#e58fa9','#e2a52b'),
 'mama_es':('#1f4a36','#cf4a33','#e2a52b'),
 'senior':('#20232c','#d9a321','#b3261e'),
 'tourney':('#1c2c52','#e8713a','#e2a52b'),
 'badge':('#234a70','#e2a52b','#c9482f'),
 'coquette':('#8a1c42','#f2a9bf','#e2a52b'),
 'team':('#1b2a49','#c9342c','#e2a52b'),
}
def theme(key,mode):
    ink,acc,acc2=PAL[key]
    if mode=='light': return dict(FG=ink,KN=CREAM,DK=ink,ACC=acc,ACC2=acc2,BALLBG='#fffdf6',BALLFG=ink)
    return dict(FG=CREAM,KN=ink,DK=ink,ACC=acc,ACC2=acc2,BALLBG=CREAM,BALLFG='#1a1c22')
def shadow(fn,dx,dy,col):  # fn(fill,extra)->svg
    return f'<g transform="translate({dx} {dy})">{fn(col)}</g>'
def nn(name,num,sep=' · '):
    return f'{name}{sep}#{num}'

def varsity(t,role='MOM',name='MIA',num='7',**k):
    s=ARC('SOCCER',2250,4050,3050,600,'Graduate',t['FG'],ls=90,pid='v1',stroke=t['FG'],sw=16)
    f=lambda fill,st=None: T(role,2250,2720,1750,'Alfa Slab One',fill,fit=3850,stroke=st,sw=64 if st else 0)
    s+=shadow(lambda c:T(role,2250,2720,1750,'Alfa Slab One',c,fit=3850,stroke=c,sw=64),46,46,t['FG'])
    s+=T(role,2250,2720,1750,'Alfa Slab One',t['ACC'],fit=3850,stroke=t['FG'],sw=64)
    y=3120
    s+=f'<rect x="420" y="{y-16}" width="1560" height="32" fill="{t["FG"]}"/><rect x="2520" y="{y-16}" width="1560" height="32" fill="{t["FG"]}"/>'
    s+=f'<rect x="420" y="{y+44}" width="1560" height="12" fill="{t["ACC"]}"/><rect x="2520" y="{y+44}" width="1560" height="12" fill="{t["ACC"]}"/>'
    s+=ball(2250,y+10,190,-12)
    s+=T(nn(name.upper(),num,'  ·  '),2250,3760,520,'Graduate',t['FG'],ls=40,fit=3600)
    s+=T('GAME DAY  ·  EVERY DAY',2250,4080,170,'Oswald',t['ACC2'],ls=90,weight=600)
    return s
def script(t,role='MAMA',name='MIA',num='7',**k):
    g=f'<g transform="rotate(-6 2250 2000)">'
    g+=T('Soccer',2180,1900,1700,'Yellowtail',t['ACC'],extra='transform="translate(34 34)"')
    g+=T('Soccer',2180,1900,1700,'Yellowtail',t['FG'])
    g+=f'<path d="M 560,2190 C 1600,2300 2800,2290 3620,2150 L 3640,2262 C 2800,2420 1600,2440 560,2330 Z" fill="{t["ACC"]}"/>'
    g+=ball(3880,2130,250,18)
    g+='</g>'
    s=g
    s+=T(role,2250+26,3200+26,820,'Alfa Slab One',t['FG'],ls=150,fit=3500)
    s+=T(role,2250,3200,820,'Alfa Slab One',t['ACC'],ls=150,fit=3500)
    s+=T(f"#{num}  ·  {name.upper()}'S BIGGEST FAN",2250,3740,300,'Oswald',t['FG'],ls=70,weight=600,fit=3500)
    s+=star(2250,4020,70,t['ACC2'])+star(2020,4020,46,t['ACC2'])+star(2480,4020,46,t['ACC2'])
    return s
def shield(t,role='DAD',name='MIA',num='7',**k):
    p='M 750,480 L 3750,480 L 3750,2700 C 3750,3520 3020,4030 2250,4400 C 1480,4030 750,3520 750,2700 Z'
    s=f'<path d="{p}" fill="{t["FG"]}"/>'
    s+=f'<path d="{p}" fill="none" stroke="{t["KN"]}" stroke-width="26" transform="translate(2250 2350) scale(0.925) translate(-2250 -2350)"/>'
    s+=star(2250,870,130,t['ACC'])+star(1860,910,85,t['ACC'])+star(2640,910,85,t['ACC'])
    s+=T('SOCCER',2250,1640,760,'League Gothic',t['KN'],ls=50)
    s+=T(role,2250,2560,1000,'Alfa Slab One',t['KN'],fit=2500)
    s+=ribbon(2250,2920,3300,470,t['ACC'],t['ACC2'],t['DK'])
    s+=T(name.upper(),2250,3040,330,'Graduate',t['DK'],ls=60,fit=2900)
    s+=T(f'#{num}',2250,3960,1000,'Jersey 25',t['ACC'],fit=1700)
    return s
def favorite(t,role='GRANDMA',name='MIA',num='7',**k):
    s=T('MY FAVORITE',2250,760,330,'Oswald',t['FG'],ls=150,weight=600)
    s+=T('Player',2250+30,1760+30,1350,'Yellowtail',t['ACC'])+T('Player',2250,1760,1350,'Yellowtail',t['FG'])
    s+=T('CALLS ME',2250,2500,330,'Oswald',t['FG'],ls=150,weight=600)
    s+=T(role,2250+34,3450+34,1050,'Abril Fatface',t['ACC'],fit=3900)+T(role,2250,3450,1050,'Abril Fatface',t['FG'],fit=3900)
    y=3780
    s+=f'<rect x="700" y="{y-10}" width="1240" height="20" fill="{t["FG"]}"/><rect x="2560" y="{y-10}" width="1240" height="20" fill="{t["FG"]}"/>'+ball(2250,y,170,-12)
    s+=T(nn(name,num),2250,4360,460,'DM Serif Display',t['FG'],ls=20,fit=3400)
    return s
def mama_es(t,role='MAMÁ',name='MIA',num='7',**k):
    s=ARC('ORGULLOSA',2250,3500,2700,340,'Oswald',t['ACC'],ls=190,weight=600,pid='e1')
    s+=T(role,2250+42,2330+42,1500,'Bowlby One',t['ACC'],fit=3800)+T(role,2250,2330,1500,'Bowlby One',t['FG'],fit=3800)
    s+=T('DE FUTBOLISTA',2250,3020,640,'Bebas Neue',t['FG'],ls=70,fit=3800)
    y=3290
    s+=f'<rect x="560" y="{y-11}" width="1400" height="22" fill="{t["FG"]}"/><rect x="2540" y="{y-11}" width="1400" height="22" fill="{t["FG"]}"/>'+ball(2250,y,170,-12)
    s+=T(nn(name.upper(),num,'  ·  '),2250,3890,520,'Bebas Neue',t['ACC'],ls=50,fit=3400)
    s+=T('MI CORAZÓN ESTÁ EN LA CANCHA',2250,4220,200,'Oswald',t['FG'],ls=80,weight=500,fit=3500)
    return s
def senior(t,role='SOCCER MOM',name='MIA',num='7',year='2027',**k):
    s=ARC('SENIOR',2250,4050,3050,560,'Graduate',t['FG'],ls=160,pid='s1')
    s+=T(role,2250+30,2080+30,800,'Alfa Slab One',t['ACC'],fit=3900)+T(role,2250,2080,800,'Alfa Slab One',t['FG'],fit=3900)
    s+=f'<rect x="560" y="2400" width="800" height="18" fill="{t["FG"]}"/><rect x="3140" y="2400" width="800" height="18" fill="{t["FG"]}"/>'
    s+=T('CLASS OF',2250,2490,230,'Oswald',t['FG'],ls=170,weight=600)
    s+=shadow(lambda c:T(year,2250,3780,1400,'Alfa Slab One',c,stroke=c,sw=56,ls=30),42,42,t['FG'])
    s+=T(year,2250,3780,1400,'Alfa Slab One',t['ACC'],stroke=t['FG'],sw=56,ls=30)
    s+=ribbon(2250,4250,2900,430,t['FG'],t['ACC2'],t['ACC2'])
    s+=T(nn(name.upper(),num,'  ·  '),2250,4358,300,'Graduate',t['KN'],ls=50,fit=2600)
    return s
def tourney(t,role='SOCCER MOM',name='MIA',num='7',**k):
    s=T('TOURNAMENT',2250,1230,980,'Anton',t['FG'],fit=3900,ls=10)
    s+=f'<g transform="rotate(-5 2250 1900)">'+T('Weekend',2250+26,2060+26,1000,'Yellowtail',t['FG'])+T('Weekend',2250,2060,1000,'Yellowtail',t['ACC'])+'</g>'
    items=['CLEATS & SHIN GUARDS','COOLER FULL OF SNACKS','CAMP CHAIR','COFFEE. MORE COFFEE.','NO VOICE BY SUNDAY']
    y=2760
    for i,it in enumerate(items):
        yy=y+i*370
        s+=f'<rect x="760" y="{yy-205}" width="230" height="230" rx="26" fill="none" stroke="{t["FG"]}" stroke-width="30"/>'
        s+=f'<path d="M 800,{yy-95} L 870,{yy-20} L 1040,{yy-250}" fill="none" stroke="{t["ACC"]}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>'
        s+=T(it,1130,yy,225,'Oswald',t['FG'],anchor='start',ls=40,weight=600)
    s+=f'<rect x="700" y="4530" width="3100" height="22" fill="{t["FG"]}"/>'
    s+=T(f'{role}  ·  #{num} {name.upper()}',2250,4930,360,'Bebas Neue',t['ACC'],ls=70,fit=3100)
    return s
def badge(t,role='MOM',name='MIA',num='7',**k):
    cx,cy=2250,2400
    s=f'<circle cx="{cx}" cy="{cy}" r="1960" fill="none" stroke="{t["FG"]}" stroke-width="44"/><circle cx="{cx}" cy="{cy}" r="1880" fill="none" stroke="{t["ACC"]}" stroke-width="16"/><circle cx="{cx}" cy="{cy}" r="1300" fill="none" stroke="{t["FG"]}" stroke-width="26"/>'
    s+=ARC(f'PROUD SOCCER {role}',cx,cy,1450,400,'Bebas Neue',t['FG'],ls=70,pid='b1')
    s+=ARC('GAME DAY · EVERY DAY',cx,cy,1760,330,'Bebas Neue',t['FG'],ls=70,bottom=True,pid='b2')
    s+=star(cx-1590,cy+60,85,t['ACC'])+star(cx+1590,cy+60,85,t['ACC'])
    s+=ball(cx,cy-330,720,-12)
    s+=ribbon(cx,cy+640,3300,480,t['ACC'],t['ACC2'],t['DK'])
    s+=T(nn(name.upper(),num,'  ·  '),cx,cy+760,340,'Graduate',t['DK'],ls=50,fit=2800)
    return s
def bow(cx,cy,sc,fill,line):
    L='M 0,0 C -230,-400 -820,-440 -800,-40 C -790,330 -300,250 0,0 Z'
    TL='M -50,70 C -210,360 -430,560 -540,830 L -350,770 L -265,915 C -170,630 -30,350 55,95 Z'
    g=f'<g transform="translate({cx} {cy}) scale({sc})" stroke="{line}" stroke-width="{26/sc*1.1:.1f}" stroke-linejoin="round" stroke-linecap="round" fill="{fill}">'
    g+=f'<path d="{TL}"/><path d="{TL}" transform="scale(-1 1)"/><path d="{L}"/><path d="{L}" transform="scale(-1 1)"/>'
    g+=f'<path d="M -110,-20 C -330,-170 -560,-190 -650,-80" fill="none"/><path d="M -110,-20 C -330,-170 -560,-190 -650,-80" fill="none" transform="scale(-1 1)"/>'
    g+=f'<path d="M -110,-150 C -40,-185 40,-185 110,-150 C 150,-50 150,60 110,160 C 40,195 -40,195 -110,160 C -150,60 -150,-50 -110,-150 Z"/></g>'
    return g
def coquette(t,role='MOM',name='Mia',num='7',**k):
    s=bow(2250,640,1.0,t['ACC'],t['FG'])
    s+=T('Soccer',2250,2420,1150,'Playfair Display',t['FG'],weight=700,style='italic')
    s+=T(role,2250+30,3470+30,1150,'DM Serif Display',t['ACC'],ls=140,fit=3700)+T(role,2250,3470,1150,'DM Serif Display',t['FG'],ls=140,fit=3700)
    s+=T(f'{name} · no. {num}',2250,4180,700,'Sacramento',t['FG'],fit=3200,stroke=t['FG'],sw=8)
    return s
def team(t,role='MOM',name='MIA',num='7',teamname='WILDCATS',**k):
    s=ARC(teamname,2250,5250,4400,560,'Graduate',t['FG'],ls=110,pid='t1',fit=4300)
    s+=f'<text x="2250" y="2620" font-size="1400" font-family="\'Anton\'" fill="{t["FG"]}" text-anchor="middle" letter-spacing="20" data-ballchar="1" data-ballr="0.232" data-bally="0.545">S<tspan fill="none">O</tspan>CCER</text>'
    s+=ribbon(2250,3050,2700,480,t['ACC'],t['ACC2'],t['DK'])
    s+=T(role,2250,3175,350,'Graduate',CREAM,ls=120,fit=2300)
    s+=T(nn(name.upper(),num,'  ·  '),2250,3880,470,'Graduate',t['FG'],ls=40,fit=3500)
    return s
D={'varsity':varsity,'script':script,'shield':shield,'favorite':favorite,'mama_es':mama_es,'senior':senior,'tourney':tourney,'badge':badge,'coquette':coquette,'team':team}
def build(key,mode='light',bg='transparent',**kw):
    t=theme(key,mode); return page(D[key](t,**kw),t,bg)
def render(jobs):  # jobs: list of (key,mode,bg,out,w,kw)
    spec=[]
    for i,(key,mode,bg,out,w,kw) in enumerate(jobs):
        h=f'/root/soccer/out/_{os.path.basename(out)}.html'; open(h,'w').write(build(key,mode,bg,**kw)); spec.append({'html':h,'out':out,'w':w})
    subprocess.run(['node','render.mjs',json.dumps(spec)],cwd='/root/soccer',check=True)
if __name__=='__main__':
    keys=sys.argv[1].split(',') if len(sys.argv)>1 else list(D)
    jobs=[]
    for k in keys:
        jobs.append((k,'light','#f4efe2',f'/root/soccer/out/pv_{k}_l.png',600,{}))
        jobs.append((k,'dark','#3f4245',f'/root/soccer/out/pv_{k}_d.png',600,{}))
    render(jobs)
    from PIL import Image
    ims=[Image.open(j[3]).convert('RGB') for j in jobs]
    for n in range(0,len(ims),6):
        ch=ims[n:n+6]; sh=Image.new('RGB',(600*len(ch),720)); [sh.paste(im,(i*600,0)) for i,im in enumerate(ch)]; sh.save(f'/root/soccer/out/sheet_{n//6}.jpg',quality=88)
