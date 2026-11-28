"""Documented to-be process as a Petri net (intake and closing collapsed; full net in outputs/tobe.pnml)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.dirname(__file__))
from common import *; from svgk import *
SL='#3b4257'; LSL='#e9ecf3'
s=S(1135,370)
TW,TH=150,66; R=16; step=215; x0=30
def place(x,y,tok=False,final=False):
    s.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#fff" stroke="{SL}" stroke-width="2.8"/>')
    if tok: s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="{SL}"/>')
    if final: s.add(f'<circle cx="{x}" cy="{y}" r="{R-5}" fill="none" stroke="{SL}" stroke-width="2"/>')
def trans(x,y,lab,red=False,dash=False):
    c=RED if red else SL
    s.add(f'<rect x="{x-TW/2}" y="{y-TH/2}" width="{TW}" height="{TH}" rx="4" fill="{"#fbe9e5" if red else LSL}" stroke="{c}" stroke-width="{3.4 if red else 2.6}" {"stroke-dasharray=\"8 5\"" if dash else ""}/>')
    l=lab.split('\n')
    for i,t in enumerate(l): s.text(x,y+8+i*23-(len(l)-1)*11.5,t,20,RED if red else INK,weight=600 if red else 500)
def tau(x,y,name):
    s.add(f'<rect x="{x-7}" y="{y-22}" width="14" height="44" fill="{SL}"/>'); s.text(x+16,y+8,'τ',22,INK,'start',600); s.text(x,y+48,name,18,INK2)
def arc(x1,y1,x2,y2): s.path(f'M{x1},{y1} L{x2},{y2}',SL,2.4)
rows=[[('Intake\n(5 steps)',0),('Prepare\ncalculation',0),('Order\nvaluation',0),('Receive\nresult',0),('Update\nloan (LTV)',0)],
      [('Recalculate\n= the loop',1),('Submit for\napproval',2),('Credit\napproval',2),('Finalize &\nrecommend',0)]]
ys=[60,220]
for r,row in enumerate(rows):
    y=ys[r]
    if r==0: place(x0,y,tok=True)
    for k,(lab,kind) in enumerate(row):
        px=x0+k*step; tx=px+step/2; nx=px+step
        arc(px+R,y,tx-TW/2-1,y); trans(tx,y,lab,red=kind==1,dash=kind==2); arc(tx+TW/2,y,nx-R-1,y)
        place(nx,y,final=(r==1 and k==3))
    if r==0:
        ex=x0+5*step; cy=140
        s.path(f'M{ex},{y+R} L{ex},{cy-12} Q{ex},{cy} {ex-12},{cy} L{x0+12},{cy} Q{x0},{cy} {x0},{cy+12} L{x0},{ys[1]-12} Q{x0},{ys[1]} {x0+12},{ys[1]} L{x0+step/2-TW/2-1},{ys[1]}',SL,2.4)
y=ys[1]; ty=y+78
# skip recalc: from row2 start (connector) to place after Recalculate
p1=x0+step
s.path(f'M{x0},{y-36} L{x0},{ty-12} Q{x0},{ty} {x0+12},{ty} L{x0+step/2-8},{ty}',SL,2.4); s.path(f'M{x0+step/2+7},{ty} L{p1-12},{ty} Q{p1},{ty} {p1},{ty-12} L{p1},{y+R+1}',SL,2.4)
tau(x0+step/2,ty,'skip')
# skip approval: from p1 to p3
p3=x0+3*step; tx2=x0+2*step
s.path(f'M{p1+6},{y+R-2} L{p1+40},{ty-12} Q{p1+46},{ty} {p1+58},{ty} L{tx2-8},{ty}',SL,2.4); s.path(f'M{tx2+7},{ty} L{p3-58},{ty} Q{p3-46},{ty} {p3-40},{ty-12} L{p3-6},{y+R-2}',SL,2.4)
tau(tx2,ty,'skip')
open('figures/v3_net.svg','w').write(s.svg())
