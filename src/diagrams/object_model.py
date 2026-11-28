"""Object model of the event log: loans, valuations, properties."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.dirname(__file__))
from common import *; from svgk import *
SL='#3b4257'; LSL='#e9ecf3'; G='#9aa3b5'
s=S(560,250)
def box(x,y,w,h,title,sub,ev,c,lc):
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{lc}" stroke="{c}" stroke-width="2.6"/>')
    s.add(f'<path d="M{x},{y+36} L{x},{y+10} Q{x},{y} {x+10},{y} L{x+w-10},{y} Q{x+w},{y} {x+w},{y+10} L{x+w},{y+36} Z" fill="{c}"/>')
    s.text(x+w/2,y+26,title,21,'#fff',weight=700)
    s.text(x+w/2,y+64,sub,20,INK,weight=600); s.text(x+w/2,y+89,ev,17,INK2)
box(4,8,196,100,'Loan','12,367','13 event types',SL,LSL)
box(360,8,196,100,'Valuation','15,078','2 event types',ORANGE,LORANGE)
box(182,146,196,100,'Property','11,953','master data',G,'#f1f2f6')
s.path('M202,58 L358,58',INK2,2.4,arrow=False); s.label(280,47,'1 : 1–4',19,INK,weight=700); s.label(280,82,'via orders',17,INK2)
s.path('M115,110 L215,146',INK2,2.4,arrow=False); s.label(140,145,'n : 1',17,INK,weight=600)
s.path('M445,110 L345,146',INK2,2.4,arrow=False); s.label(420,145,'n : 1',17,INK,weight=600)
open('figures/v4_om.svg','w').write(s.svg())
