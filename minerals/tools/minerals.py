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
M['Stone']=('<defs>'+rg('stA',[(0,'#E2E4E9'),(.4,'#A3A6AF'),(1,'#55585F')])+'</defs>'
 '<ellipse cx="24" cy="40" rx="14" ry="2.4" fill="#000" opacity=".12"/>'
 '<path d="M9 31c-2-6.5 1.5-14 8.5-17 6.5-2.8 15-1.8 19.5 3 4.5 5 4.2 12.5-1 17.6-5 4.8-14 5.6-20 3.2C12.6 36.4 10 34 9 31z" fill="url(#stA)" stroke="#4A4D55" stroke-width=".8"/>'
 '<ellipse cx="19" cy="19.5" rx="6.5" ry="2.4" transform="rotate(-22 19 19.5)" fill="#FFFFFF" opacity=".6"/><circle cx="27.5" cy="16.5" r="1.1" fill="#FFFFFF" opacity=".7"/>')
pts={'a':(13,13),'b':(27,8),'c':(40,15),'d':(41,31),'e':(30,40),'f':(15,39),'g':(8,30)}
fac=[('a','b','#A7B0BD'),('b','c','#7E8794'),('c','d','#4A525D'),('d','e','#363C45'),('e','f','#59616C'),('f','g','#6D7581'),('g','a','#8E97A3')]
iron='<ellipse cx="24" cy="42" rx="14" ry="2.2" fill="#000" opacity=".12"/>'
for p,q,c in fac:
    iron+=f'<path d="M{pts[p][0]} {pts[p][1]}L{pts[q][0]} {pts[q][1]}L26 22z" fill="{c}" stroke="#262B32" stroke-width=".6" stroke-linejoin="round"/>'
iron+='<path d="M14.5 13.2L26.5 9" stroke="#FFFFFF" stroke-width="1.2" stroke-linecap="round" opacity=".75"/>'+spark(25.5,16,2.4,.85)
M['Iron']=iron
def ingot(k,front,top,edge,extra=''):
    return ('<defs>'+lg(k+'F',front)+lg(k+'T',top,0,0,1,1)+'</defs>'
     '<ellipse cx="24" cy="41.5" rx="20" ry="2.3" fill="#000" opacity=".14"/>'
     f'<path d="M4.5 38.5h39l-6.5-15.5h-26z" fill="url(#{k}F)" stroke="{edge}" stroke-width=".9" stroke-linejoin="round"/>'
     f'<path d="M11 23h26l-4-9.5h-18z" fill="url(#{k}T)" stroke="{edge}" stroke-width=".9" stroke-linejoin="round"/>'
     '<path d="M17 15.2h7.6l-1.5 6.2h-8.3z" fill="#FFFFFF" opacity=".55"/>'
     '<path d="M8.6 35.6l5-10.4" stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" opacity=".5"/>'+extra)
M['Copper']=ingot('cu',[(0,'#FFC09A'),(.3,'#D9784A'),(.65,'#8E3F1C'),(1,'#C9744A')],[(0,'#FFE0CC'),(1,'#D98A5F')],'#5E2810')
M['Bronze']=ingot('br',[(0,'#F2D19E'),(.3,'#B9843E'),(.65,'#6E4A1C'),(1,'#B98A48')],[(0,'#FBE7C2'),(1,'#C69652')],'#4E3310')
M['Silver']=ingot('ag',[(0,'#FFFFFF'),(.3,'#D3D8E0'),(.65,'#868F9D'),(1,'#DDE2E9')],[(0,'#FFFFFF'),(1,'#BCC3CE')],'#59616E')
M['Gold']=ingot('au',[(0,'#FFF3B0'),(.3,'#F4C430'),(.65,'#A67608'),(1,'#F2C84E')],[(0,'#FFF8D2'),(1,'#EEC23A')],'#6E4D04',spark(35,27,2.8,.95))
M['Platinum']=ingot('pt',[(0,'#F4F7FF'),(.3,'#C9D2EA'),(.65,'#6F7C9E'),(1,'#D6DDF0')],[(0,'#FFFFFF'),(1,'#B9C4E0')],'#46506E',
 '<path d="M17 31h14" stroke="#46506E" stroke-width="1" stroke-linecap="round" opacity=".45"/>'+spark(36,26,3.2,1)+spark(12.5,31.5,1.9,.95)+spark(30,11,1.6,.9))
M['Pearl']=('<defs>'+rg('prA',[(0,'#FFFFFF'),(.3,'#FBF6EF'),(.7,'#E6D6C4'),(1,'#A8937B')])+lg('prB',[(0,'#F6C3CF'),(.5,'#E9E3F7'),(1,'#BDE9E3')],0,0,1,1)+'</defs>'
 '<ellipse cx="24" cy="42" rx="11" ry="2" fill="#000" opacity=".14"/>'
 '<circle cx="24" cy="24" r="16" fill="url(#prA)" stroke="#8F7C66" stroke-width=".9"/>'
 '<circle cx="24" cy="24" r="14.3" fill="none" stroke="url(#prB)" stroke-width="2" opacity=".65"/>'
 '<ellipse cx="18.5" cy="17" rx="5" ry="3.2" transform="rotate(-30 18.5 17)" fill="#FFFFFF" opacity=".95"/><circle cx="29" cy="31" r="1.4" fill="#FFFFFF" opacity=".7"/>')
def cut(k,outer,table,cols,tg,edge,gl):
    o=' '.join(f'{x},{y}' for x,y in outer); t=' '.join(f'{x},{y}' for x,y in table)
    out='<defs>'+lg(k+'T',tg,0,0,1,1)+'</defs><ellipse cx="24" cy="44.5" rx="12" ry="1.8" fill="#000" opacity=".14"/>'
    n=len(outer)
    for i in range(n):
        j=(i+1)%n
        out+=f'<polygon points="{outer[i][0]},{outer[i][1]} {outer[j][0]},{outer[j][1]} {table[j][0]},{table[j][1]} {table[i][0]},{table[i][1]}" fill="{cols[i%len(cols)]}" stroke="{edge}" stroke-width=".5" stroke-linejoin="round"/>'
    out+=f'<polygon points="{t}" fill="url(#{k}T)" stroke="{edge}" stroke-width=".6" stroke-linejoin="round"/>'
    out+=f'<polygon points="{o}" fill="none" stroke="{edge}" stroke-width=".9" stroke-linejoin="round"/>'
    return out+gl
M['Sapphire']=cut('sa',[(15,6),(33,6),(42,15),(42,33),(33,42),(15,42),(6,33),(6,15)],[(18.5,14),(29.5,14),(34,18.5),(34,29.5),(29.5,34),(18.5,34),(14,29.5),(14,18.5)],
 ['#5C8DF2','#1F44A8','#3466D8','#132F7A','#2A56C4','#18388F','#4677E4','#1A3D99'],[(0,'#B5CCFF'),(.45,'#4D7FEA'),(1,'#1C3E9E')],'#10275F',
 '<path d="M19 16.5l6-1" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round" opacity=".85"/>'+spark(30,19,3,1)+spark(17,37,1.6,.8))
ro=[(round(24+16*math.sin(2*math.pi*i/12),1),round(24-19*math.cos(2*math.pi*i/12),1)) for i in range(12)]
rt=[(round(24+8*math.sin(2*math.pi*i/12),1),round(24-10*math.cos(2*math.pi*i/12),1)) for i in range(12)]
M['Ruby']=cut('ru',ro,rt,['#F0536C','#8E0C22','#D2213F','#6E0A1B','#E23A55','#A3132C'],[(0,'#FFC2CC'),(.45,'#EC3D5A'),(1,'#8E0C22')],'#5A0613',
 spark(28.5,17,3,1)+spark(17.5,32,1.6,.8))
cr=[((5,21),(13,13),(14,21),'#E8F7FF'),((13,13),(19,13),(14,21),'#FFFFFF'),((19,13),(14,21),(24,21),'#BFE6FA'),((19,13),(29,13),(24,21),'#F4FBFF'),((29,13),(24,21),(34,21),'#A9DCF5'),((29,13),(35,13),(34,21),'#FFFFFF'),((35,13),(43,21),(34,21),'#CDEEFC'),
    ((5,21),(14,21),(24,43),'#9ED6F2'),((14,21),(24,21),(24,43),'#E6F7FF'),((24,21),(34,21),(24,43),'#B6E3F8'),((34,21),(43,21),(24,43),'#7CC2EA')]
dia='<ellipse cx="24" cy="45.5" rx="10" ry="1.6" fill="#000" opacity=".14"/>'
for p,q,r,c in cr:
    dia+=f'<polygon points="{p[0]},{p[1]} {q[0]},{q[1]} {r[0]},{r[1]}" fill="{c}" stroke="#5F9CC6" stroke-width=".5" stroke-linejoin="round"/>'
dia+='<polygon points="13,13 35,13 43,21 24,43 5,21" fill="none" stroke="#4A88B5" stroke-width=".9" stroke-linejoin="round"/>'+spark(36,8,3.6,1)+spark(10,27,2,.9)+spark(29,30,1.6,.8)
M['Diamond']=dia
ORDER=['Stone','Iron','Copper','Bronze','Silver','Gold','Platinum','Pearl','Sapphire','Ruby','Diamond']
