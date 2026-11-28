import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.dirname(__file__))
from common import *; from svgk import *
TW,TH=138,58; R=15; step=200; x0=42
rowsY=[58,208,358]
s=S(1090,500)
def place(x,y,tok=False,final=False,name=''):
    s.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#fff" stroke="{NAVY}" stroke-width="2.6"/>')
    if tok: s.add(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{NAVY}"/>')
    if final: s.add(f'<circle cx="{x}" cy="{y}" r="{R-5}" fill="none" stroke="{NAVY}" stroke-width="1.8"/>')
    if name: s.text(x,y-R-8,name,14,INK2,family='JetBrains Mono')
def trans(x,y,lab,badge=None,opt=False):
    s.add(f'<rect x="{x-TW/2}" y="{y-TH/2}" width="{TW}" height="{TH}" rx="4" fill="{LBLUE if not opt else "#f1f3f9"}" stroke="{BLUE}" stroke-width="2.4" {"stroke-dasharray=\"7 4\"" if opt else ""}/>')
    l=lab.split('\n')
    for i,t in enumerate(l): s.text(x,y+6+i*20-(len(l)-1)*10,t,16.5,INK,weight=500)
    if badge:
        bw=len(badge)*8.6+20
        s.add(f'<rect x="{x-bw/2}" y="{y+TH/2+6}" width="{bw}" height="25" rx="12.5" fill="{RED}"/>'); s.text(x,y+TH/2+24,badge,14.5,'#fff',weight=600)
def tau(x,y,name):
    s.add(f'<rect x="{x-7}" y="{y-20}" width="14" height="40" fill="{NAVY}"/>'); s.text(x+14,y+7,'τ',19,INK,'start',600)
    s.text(x,y+40,name,14,INK2,family='JetBrains Mono')
def arc(x1,y1,x2,y2): s.path(f'M{x1},{y1} L{x2},{y2}',NAVY,2.2)
rows=[[('Request\nreceived',None,False),('Initiate\ncase',None,False),('Collect\ndocuments',None,False),('Update\ncustomer','1,350',False),('Create\nloan case',None,False)],
      [('Prepare\ncalculation',None,False),('Order\nvaluation','3,013 log · 302 model',False),('Receive\nresult','387',False),('Update\nloan (LTV)','1,627',False),('Recalculate',None,True)],
      [('Submit for\napproval',None,True),('Credit\napproval',None,True),('Finalize\ncalculation',None,False),('Recommend.\ncompleted',None,False)]]
pi=0
for r,row in enumerate(rows):
    y=rowsY[r]
    if r==0: place(x0,y,tok=True,name='p0')
    for k,(lab,b,opt) in enumerate(row):
        px=x0+k*step; tx=px+step/2; nx=px+step
        arc(px+R,y,tx-TW/2-1,y); trans(tx,y,lab,b,opt); arc(tx+TW/2,y,nx-R-1,y)
        pi+=1; place(nx,y,name=f'p{pi}',final=(pi==14))
    if r<2:
        endx=x0+len(row)*step; ny=rowsY[r+1]; cy=y+(ny-y)/2+(6 if r==0 else 40)
        # connector: from end place down, back left, into next row's first transition
        s.path(f'M{endx},{y+R} L{endx},{cy-12} Q{endx},{cy} {endx-12},{cy} L{x0+12},{cy} Q{x0},{cy} {x0},{cy+12} L{x0},{ny-12} Q{x0},{ny} {x0+12},{ny} L{x0+step/2-TW/2-1},{ny}',NAVY,2.2)
# skip_recalc: p9 -> tau -> p10 (row 2)
y=rowsY[1]; p9=x0+4*step; p10=x0+5*step; ty=y+72; tx=p9+step/2
tau(tx,ty,'skip_recalc')
s.path(f'M{p9},{y+R} L{p9},{ty-12} Q{p9},{ty} {p9+12},{ty} L{tx-8},{ty}',NAVY,2.2); s.path(f'M{tx+7},{ty} L{p10-12},{ty} Q{p10},{ty} {p10},{ty-12} L{p10},{y+R+1}',NAVY,2.2)
# skip_approval: p10 -> tau -> p12 : on row 3 p10 is represented by the connector; draw from row3 start? use p11 position region
y=rowsY[2]; p12=x0+2*step; ty=y+78; tx=x0+step
# source: branch off the connector just before 'Submit' at x0 on row3
s.path(f'M{x0},{y-30} L{x0},{ty-12} Q{x0},{ty} {x0+12},{ty} L{tx-8},{ty}',NAVY,2.2)
s.path(f'M{tx+7},{ty} L{p12-12},{ty} Q{p12},{ty} {p12},{ty-12} L{p12},{y+R+1}',NAVY,2.2)
tau(tx,ty,'skip_approval')
s.text(x0+18,y-38,'',12)
s.text(x0+4*step+100,rowsY[1]-40,'removed in “calculate once” (§5)',14,RED,weight=600)
# legend
lx=x0+4*step+20; ly=rowsY[2]+60
s.add(f'<rect x="{lx-160}" y="{ly-16}" width="46" height="22" rx="11" fill="{RED}"/>'); s.text(lx-137,ly,'n',14,'#fff',weight=600)
s.text(lx-106,ly,'alignment moves vs. to-be (count of moves)',14.5,INK2,'start')
s.add(f'<rect x="{lx-160}" y="{ly+14}" width="46" height="22" rx="4" fill="#f1f3f9" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"/>'); s.text(lx-106,ly+30,'optional: XOR with silent τ',14.5,INK2,'start')
s.text(lx-160,ly+62,'M₀ = [p0]   M_f = [p14]',14.5,INK2,'start',family='JetBrains Mono')
open('figures/net.svg','w').write(s.svg())
