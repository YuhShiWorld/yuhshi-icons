"""The 11 YuhShi minerals (owner, 2026-12-11), drawn here and nowhere else.

YuhViews levels shown to the public under a video: the more different people watch, the rarer the mineral.
Owner's words: "the symbol of the minerals based on the view counts", then "Use the real life shiny and glossy
mineral shapes". Unlike the UI icons these are full colour, like the flags, and they are not UI icons.
They describe a video's reach, never a person's worth, and are never a count. Each drawing is on a 48 x 48 grid.

Edit the drawings here, then run from the repo root:
    python3 minerals/tools/build.py && python3 minerals/tools/preview.py
"""
import math

def lg(i,stops,x1=0,y1=0,x2=0,y2=1):
    st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>'
def rg(i,stops,cx='38%',cy='32%',r='72%'):
    st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">{st}</radialGradient>'
def spark(x,y,r,op=1):
    return f'<path d="M{x} {y-r}L{x+r*0.28} {y-r*0.28}L{x+r} {y}L{x+r*0.28} {y+r*0.28}L{x} {y+r}L{x-r*0.28} {y+r*0.28}L{x-r} {y}L{x-r*0.28} {y-r*0.28}z" fill="#FFFFFF" opacity="{op}"/>'
M={}
SH=lambda cy,rx,ry=2.2,op=.14: f'<ellipse cx="24" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}"/>'

# 1 Stone: a smooth, wide river pebble in warm taupe.
M['Stone']=('<defs>'+rg('a',[(0,'#F4EEE6'),(.35,'#CFC3B4'),(.75,'#8E8274'),(1,'#5E554B')])+'</defs>'+SH(39.5,16)+
 '<path d="M6.5 27.5c0-6.6 7.8-12.4 18.3-12.4 10.6 0 17.7 5.2 17.7 11.6 0 6.8-8 11.1-18.4 11.1C13.4 37.8 6.5 33.6 6.5 27.5z" fill="url(#a)" stroke="#5A5047" stroke-width=".8"/>'
 '<ellipse cx="18" cy="21.6" rx="7.2" ry="2.3" transform="rotate(-8 18 21.6)" fill="#FFFFFF" opacity=".7"/><circle cx="29" cy="20" r="1" fill="#FFFFFF" opacity=".75"/>')

# 2 Iron: an angular chunk of ore, dark gunmetal with a cold metallic sheen.
pts={'a':(12,14),'b':(26,7),'c':(39,13),'d':(42,29),'e':(31,41),'f':(15,40),'g':(7,28)}
fac=[('a','b','#8A93A1'),('b','c','#626B79'),('c','d','#363C46'),('d','e','#22262D'),('e','f','#3D434D'),('f','g','#4D5460'),('g','a','#6E7785')]
iron=SH(43,15,2.2)
for p,q,c in fac:
    iron+=f'<path d="M{pts[p][0]} {pts[p][1]}L{pts[q][0]} {pts[q][1]}L25 23z" fill="{c}" stroke="#15181D" stroke-width=".6" stroke-linejoin="round"/>'
iron+='<path d="M13.6 14.2L25.8 8.4" stroke="#E6ECF5" stroke-width="1.3" stroke-linecap="round" opacity=".85"/><path d="M27 8.5L37.6 13.6" stroke="#9FB6D6" stroke-width=".9" stroke-linecap="round" opacity=".6"/>'+spark(25,15.5,2.2,.8)
M['Iron']=iron

# 3 Copper: a polished drop of copper, rosy orange.
M['Copper']=('<defs>'+rg('a',[(0,'#FFE2D0'),(.3,'#F39A6B'),(.7,'#B9552A'),(1,'#6E2A0E')],'40%','38%','70%')+'</defs>'+SH(43,10.5,2)+
 '<path d="M24 4.5C24 4.5 37.5 19 37.5 28.2C37.5 35.8 31.5 41.5 24 41.5S10.5 35.8 10.5 28.2C10.5 19 24 4.5 24 4.5z" fill="url(#a)" stroke="#5E240C" stroke-width=".85"/>'
 '<path d="M17.6 24.4c.6-4.4 3.4-8.8 6-12" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".7"/><ellipse cx="18.8" cy="31.5" rx="2.2" ry="3.2" fill="#FFFFFF" opacity=".25"/>'+spark(29.5,25,2.2,.85))

# 4 Bronze: a rounded triangular medallion with a bevelled face, deep antique brown.
def reul(cx,cy,r,sc):
    v=[(cx,cy-r*sc),(cx+r*sc*0.866,cy+r*sc*0.5),(cx-r*sc*0.866,cy+r*sc*0.5)]; a=r*sc*1.732
    return f'M{v[0][0]:.1f} {v[0][1]:.1f}A{a:.1f} {a:.1f} 0 0 1 {v[1][0]:.1f} {v[1][1]:.1f}A{a:.1f} {a:.1f} 0 0 1 {v[2][0]:.1f} {v[2][1]:.1f}A{a:.1f} {a:.1f} 0 0 1 {v[0][0]:.1f} {v[0][1]:.1f}z'
M['Bronze']=('<defs>'+lg('a',[(0,'#E9B676'),(.45,'#9A5E25'),(1,'#4A2A0C')],0,0,1,1)+lg('b',[(0,'#F6D3A0'),(.5,'#B67A3A'),(1,'#7A4A1A')],0,0,1,1)+'</defs>'+SH(42.5,13,2.2)+
 f'<path d="{reul(24,25.5,17.5,1)}" fill="url(#a)" stroke="#3A2007" stroke-width=".9"/>'
 f'<path d="{reul(24,25.5,17.5,.7)}" fill="url(#b)" stroke="#5A3410" stroke-width=".7"/>'
 '<path d="M19.6 19.4c1.4-2.4 2.8-3.9 4.4-5" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>'+spark(30,30,2,.8))

# 5 Silver: a tall polished crystal point, bright chrome.
M['Silver']=('<defs>'+lg('l',[(0,'#FFFFFF'),(.55,'#D7DCE3'),(1,'#9AA2AE')])+lg('r',[(0,'#C4CAD3'),(.5,'#7F8894'),(1,'#AEB5BF')])+lg('t',[(0,'#FFFFFF'),(1,'#E4E8EE')],0,0,1,1)+'</defs>'+SH(43.5,12,2)+
 '<path d="M24 3.5L36 12.5L24 17L12 12.5z" fill="url(#t)" stroke="#555D69" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M12 12.5L24 17V42.5L12 36z" fill="url(#l)" stroke="#555D69" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M24 17L36 12.5V36L24 42.5z" fill="url(#r)" stroke="#555D69" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M15.5 18.5V33.5" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" opacity=".9"/><path d="M20 8.6L25.5 6.6" stroke="#FFFFFF" stroke-width="1.2" stroke-linecap="round" opacity=".9"/>'+spark(30.5,26,2.4,1)+spark(27.5,11.5,1.5,.9))

# 6 Gold: the classic bar, warm and rich.
M['Gold']=('<defs>'+lg('f',[(0,'#FFF1A8'),(.3,'#F6C532'),(.65,'#A87406'),(1,'#F0BE3A')])+lg('t',[(0,'#FFF9D6'),(1,'#F0C23C')],0,0,1,1)+'</defs>'+SH(41.5,20,2.3)+
 '<path d="M4.5 38.5h39l-6.5-15.5h-26z" fill="url(#f)" stroke="#6A4A03" stroke-width=".9" stroke-linejoin="round"/>'
 '<path d="M11 23h26l-4-9.5h-18z" fill="url(#t)" stroke="#6A4A03" stroke-width=".9" stroke-linejoin="round"/>'
 '<path d="M17 15.2h7.6l-1.5 6.2h-8.3z" fill="#FFFFFF" opacity=".55"/><path d="M8.6 35.6l5-10.4" stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" opacity=".5"/>'+spark(35,27,2.8,.95))

# 7 Platinum: a polished cube, cool white with a lavender light.
M['Platinum']=('<defs>'+lg('t',[(0,'#FFFFFF'),(1,'#E6E3F7')],0,0,1,1)+lg('l',[(0,'#E2E0F2'),(1,'#A7A2CC')])+lg('r',[(0,'#9C97C2'),(1,'#5F5A8E')])+'</defs>'+SH(42.5,13,2.2)+
 '<path d="M24 6.5L39 14.8L24 23.1L9 14.8z" fill="url(#t)" stroke="#4B4677" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M9 14.8L24 23.1V40.5L9 32.2z" fill="url(#l)" stroke="#4B4677" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M24 23.1L39 14.8V32.2L24 40.5z" fill="url(#r)" stroke="#4B4677" stroke-width=".85" stroke-linejoin="round"/>'
 '<path d="M16 12.6L24.5 8.2" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".95"/><path d="M12 19.5V29" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" opacity=".6"/>'+spark(33,25,2.6,1)+spark(38,8,1.8,.9))

# 8 Pearl: a perfect sphere, creamy with a soft rainbow sheen.
M['Pearl']=('<defs>'+rg('a',[(0,'#FFFFFF'),(.3,'#FDF6EC'),(.7,'#EAD5C4'),(1,'#A98F79')])+lg('b',[(0,'#F7B9CB'),(.5,'#DCD6FA'),(1,'#AEE8DE')],0,0,1,1)+'</defs>'+SH(42,11,2)+
 '<circle cx="24" cy="24" r="16" fill="url(#a)" stroke="#8C7461" stroke-width=".9"/>'
 '<circle cx="24" cy="24" r="14.2" fill="none" stroke="url(#b)" stroke-width="2.2" opacity=".7"/>'
 '<ellipse cx="18.5" cy="17" rx="5" ry="3.2" transform="rotate(-30 18.5 17)" fill="#FFFFFF" opacity=".95"/><circle cx="29.5" cy="31" r="1.4" fill="#FFFFFF" opacity=".7"/>')

def cut(outer,table,cols,tg,edge,gl):
    t=' '.join(f'{x},{y}' for x,y in table); o=' '.join(f'{x},{y}' for x,y in outer)
    out='<defs>'+lg('t',tg,0,0,1,1)+'</defs>'+SH(45,12,1.8)
    n=len(outer)
    for i in range(n):
        j=(i+1)%n
        out+=f'<polygon points="{outer[i][0]},{outer[i][1]} {outer[j][0]},{outer[j][1]} {table[j][0]},{table[j][1]} {table[i][0]},{table[i][1]}" fill="{cols[i%len(cols)]}" stroke="{edge}" stroke-width=".5" stroke-linejoin="round"/>'
    out+=f'<polygon points="{t}" fill="url(#t)" stroke="{edge}" stroke-width=".6" stroke-linejoin="round"/>'
    out+=f'<polygon points="{o}" fill="none" stroke="{edge}" stroke-width=".9" stroke-linejoin="round"/>'
    return out+gl

# 9 Sapphire: a tall step cut (emerald cut), deep royal blue.
M['Sapphire']=cut([(15,5),(33,5),(38,10),(38,38),(33,43),(15,43),(10,38),(10,10)],[(18,12),(30,12),(31,13),(31,35),(30,36),(18,36),(17,35),(17,13)],
 ['#4F7FE8','#2E5BD0','#143A9E','#0D2A7A','#1A3F9E','#0F2F86','#3A68DA','#2550C4'],[(0,'#9FBBFF'),(.45,'#2F62D8'),(1,'#10307E')],'#0A1F55',
 '<path d="M19.5 14.5h6" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round" opacity=".85"/><path d="M19.5 16v12" stroke="#FFFFFF" stroke-width=".9" stroke-linecap="round" opacity=".35"/>'+spark(29,17,2.6,1)+spark(20,33,1.5,.8))

# 10 Ruby: an oval brilliant cut, deep crimson.
ro=[(round(24+15.5*math.sin(2*math.pi*i/12),1),round(24-19*math.cos(2*math.pi*i/12),1)) for i in range(12)]
rt=[(round(24+8*math.sin(2*math.pi*i/12),1),round(24-10*math.cos(2*math.pi*i/12),1)) for i in range(12)]
M['Ruby']=cut(ro,rt,['#E8304F','#7C0418','#C0122F','#5C0312','#D41E3E','#900A22'],[(0,'#FF9EAF'),(.45,'#D8193A'),(1,'#7C0418')],'#4A020C',
 spark(28.5,17,3,1)+spark(17.5,32,1.6,.8))

# 11 Diamond: a brilliant cut, clear white with flashes of colour (fire).
cr=[((5,21),(13,13),(14,21),'#F4FAFF'),((13,13),(19,13),(14,21),'#FFFFFF'),((19,13),(14,21),(24,21),'#E3F0FF'),((19,13),(29,13),(24,21),'#FFFFFF'),((29,13),(24,21),(34,21),'#EEE6FF'),((29,13),(35,13),(34,21),'#FFFFFF'),((35,13),(43,21),(34,21),'#E6F7FF'),
    ((5,21),(14,21),(24,43),'#C9DBEF'),((14,21),(24,21),(24,43),'#F7FBFF'),((24,21),(34,21),(24,43),'#D5E1F2'),((34,21),(43,21),(24,43),'#A3B9D6')]
dia=SH(45.5,10,1.6)
for p,q,r,c in cr:
    dia+=f'<polygon points="{p[0]},{p[1]} {q[0]},{q[1]} {r[0]},{r[1]}" fill="{c}" stroke="#7F97B8" stroke-width=".55" stroke-linejoin="round"/>'
dia+=('<path d="M15.5 22.5l6.5 13" stroke="#FFB8D2" stroke-width="1.1" stroke-linecap="round" opacity=".7"/><path d="M31 22.5l-3.8 9" stroke="#A9F0E4" stroke-width="1.1" stroke-linecap="round" opacity=".8"/><path d="M36.5 22.5l-4.5 8" stroke="#FFE9A3" stroke-width="1" stroke-linecap="round" opacity=".7"/>'
 '<polygon points="13,13 35,13 43,21 24,43 5,21" fill="none" stroke="#526C92" stroke-width="1" stroke-linejoin="round"/>'+spark(36,8,3.6,1)+spark(10,27,2,.9)+spark(28,31,1.6,.8))
M['Diamond']=dia

ORDER=['Stone','Iron','Copper','Bronze','Silver','Gold','Platinum','Pearl','Sapphire','Ruby','Diamond']
