"""Hero process map: loans and valuations, left to right, intake and closing collapsed."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
from common import *; from svgk import *
SL='#3b4257'; LSL='#e9ecf3'; G='#9aa3b5'
x=pd.read_pickle('outputs/x.pkl')
s=S(1318,445,8)
W,H=132,80; y=218; y2=370
P={'intake':(72,'Intake'),'prep':(265,'Calculate'),'order':(458,'Order\nvaluation'),'recv':(870,'Receive\nresult'),'upd':(1065,'Update\nloan'),'appr':(1248,'Approve')}
V={'perf':(565,'Perform\nvaluation'),'sub':(780,'Submit\nresult')}
def wd(c): return 2+12*c/12367
def box(x0,y0,lab,v=False,sub=None):
    s.add(f'<rect x="{x0-W/2}" y="{y0-H/2}" width="{W}" height="{H}" rx="10" fill="{LORANGE if v else LSL}" stroke="{ORANGE if v else SL}" stroke-width="3"/>')
    l=lab.split('\n'); off=-(len(l)-1)*12
    for i,t in enumerate(l): s.text(x0,y0+9+off*1.15+i*27,t,24,INK,weight=600)
def lab(x0,y0,t,size=22,fill=INK2,anchor='middle',w=500): s.label(x0,y0,t,size,fill,anchor,w)
def ln(d,c,w,dash=None): s.path(d,c,w,dash)
X=lambda k:P[k][0]
# main-row edges
ln(f'M{X("intake")+W/2},{y} L{X("prep")-W/2-3},{y}',SL,wd(12358))
ln(f'M{X("prep")+W/2},{y} L{X("order")-W/2-3},{y}',SL,wd(12030)); lab((X("prep")+X("order"))/2,y-14,'2 d')
ln(f'M{X("recv")+W/2},{y} L{X("upd")-W/2-3},{y}',SL,wd(12754))
ln(f'M{X("upd")+W/2},{y} L{X("appr")-W/2-3},{y}',SL,wd(3877+300))
# re-order self loop
o=X('order'); ln(f'M{o-35},{y-H/2} C{o-35},{y-H/2-58} {o+35},{y-H/2-58} {o+35},{y-H/2-4}',G,4); lab(o+44,y-H/2-34,'re-order · 11 d',22,INK2,'start')
# valuation lane
ln(f'M{o+30},{y+H/2} L{V["perf"][0]-25},{y2-H/2-4}',ORANGE,3.5,dash='9 6'); lab(o-8,y+H/2+62,f'queue {x.queue.median():.0f} d',22,INK2,'end')
ln(f'M{V["perf"][0]+W/2},{y2} L{V["sub"][0]-W/2-3},{y2}',ORANGE,wd(15078)); lab((V["perf"][0]+V["sub"][0])/2,y2-14,'23 min',22)
# handover 1
sx=V['sub'][0]; ln(f'M{sx+30},{y2-H/2} L{X("recv")-40},{y+H/2+4}',RED,9,dash='12 8')
lab(X('recv')+2,y2-4,f'① handover',26,RED,'start',700); lab(X('recv')+2,y2+24,f'median {x.handover.median():.0f} d',24,RED,'start',600)
# loop 2: Update -> Prepare over the top
u=X('upd'); p=X('prep')
ln(f'M{u},{y-H/2} C{u},{40} {p},{40} {p},{y-H/2-5}',RED,10)
lab((u+p)/2,40,'② wait to recalculate · median 31 d · 58% of loans',26,RED,'middle',700)
# after recalculation -> approval (bottom route)
yb=436
ln(f'M{p},{y+H/2} L{p},{yb-12} Q{p},{yb} {p+12},{yb} L{X("appr")-12},{yb} Q{X("appr")},{yb} {X("appr")},{yb-12} L{X("appr")},{y+H/2+4}',G,wd(6501))
lab(1080,yb-12,'after recalculating, to approval',21,INK2)
for k,(xx,l) in P.items(): box(xx,y,l)
for k,(xx,l) in V.items(): box(xx,y2,l,v=True)
open('figures/v3_map.svg','w').write(s.svg())
