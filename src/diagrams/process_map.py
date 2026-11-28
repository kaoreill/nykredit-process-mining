import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
from common import *; from svgk import *
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
ve=pd.read_csv('data/valuation_events.csv',parse_dates=['timestamp']).sort_values(['valuation_case_id','timestamp'])
x=pd.read_pickle('outputs/x.pkl')
def edges(df,cid):
    g=df.groupby(cid); df=df.assign(n=g.activity.shift(-1),dt=(g.timestamp.shift(-1)-df.timestamp).dt.total_seconds()/86400)
    return {(a,b):(c,m) for (a,b),(c,m) in df.dropna(subset=['n']).groupby(['activity','n']).dt.agg(['count','median']).iterrows()}
E=edges(le,'loan_case_id'); E.update(edges(ve,'valuation_case_id'))
cnt=pd.concat([le.activity,ve.activity]).value_counts()
def fmt(d): return (f'{d*1440:.0f} min' if d<1/24 else f'{d*24:.0f} h') if d<1 else f'{d:.1f} d'
NW,NH=174,56
P={'Financing Request Received':(115,70),'Initiate Case in Scoutz360':(335,70),'Collect Customer and Financial Documentation':(555,70),'Update Customer Information':(775,70),'Create Loan Case and Register Financing Details':(985,70),
'Prepare Initial Financing Calculation':(985,270),'Order Property Valuation in Vurderingsbestilling':(700,270),'Receive Valuation Result':(355,270),'Update Loan Case with Valuation and LTV':(95,270),
'Perform Property Valuation':(640,395),'Submit Valuation Result':(415,395),
'Submit Loan Case for Approval':(95,560),'Credit Approval Completed':(355,560),'Finalize Financing Calculation and Recommendation':(615,560),'Loan Recommendation Completed':(875,560)}
s=S(1080,592,30)
def wd(c): return 1.2+7*c/12367
def ed(a,b,d,lx,ly,anchor='middle',color=BLUE,dash=None,hot=False,txt=None,op=0.75):
    c,m=E[(a,b)]
    s.path(d,color,wd(c) if not hot else 7,dash,op=1 if hot else op)
    t=txt or f'{int(c):,} · {fmt(m)}'
    s.label(lx,ly,t,size=19.5 if hot else 17,fill=RED if hot else INK2,anchor=anchor,weight=700 if hot else 500)
A=list(P)
r1=A[:5]
# corridor arcs first
U,Pc=A[8],A[5]
# row1
for i in range(4):
    a,b=r1[i],r1[i+1]; x1=P[a][0]+78; x2=P[b][0]-78-2
    c,m=E[(a,b)]
    s.path(f'M{x1},70 L{x2-2},70',BLUE,wd(c),op=0.75)
    s.label((x1+x2)/2,57,fmt(m),size=15.5)

s.add(f'<circle cx="10" cy="70" r="8" fill="{BLUE}"/>'); s.path(f'M18,70 L{115-78-1},70',BLUE,2.5)
# Create->Prepare
s.path(f'M985,{70+NH/2} L985,{270-NH/2-2}',BLUE,wd(12358),op=0.75)
# Prepare->Order
ed(Pc,A[6],f'M{985-NW/2},270 L{700+NW/2+4},270',842,300,txt='2.3 d')
# Order->Receive
ed(A[6],A[7],f'M{700-NW/2},270 L{355+NW/2+4},270',527,258)
# Receive->Update
ed(A[7],U,f'M{355-NW/2},270 L{95+NW/2+4},270',225,258,txt='12,754')
# reorder self loop on Order (top)
c,m=E[(A[6],A[6])]
s.path(f'M{700-40},{270-NH/2} C{700-40},{270-NH/2-45} {700+40},{270-NH/2-45} {700+40},{270-NH/2-2}',BLUE,wd(c),op=0.75)
s.label(700,270-NH/2-50,f're-order {int(c):,} · {fmt(m)}',size=17)
# E2O order->perform
s.path(f'M{700-20},{270+NH/2} L{640+10},{395-NH/2-2}',ORANGE,3,dash='7 5')
s.label(705,340,f'queue {fmt(x.queue.median())}',anchor='start',size=17)
c,m=E[('Perform Property Valuation','Submit Valuation Result')]
s.path(f'M{640-NW/2},395 L{415+NW/2+2},395',ORANGE,wd(c),op=0.9); s.label(527,447,f'{fmt(m)}',size=17)
# handover
s.path(f'M{415-30},{395-NH/2} L{355+10},{270+NH/2+3}',RED,7,dash='9 7')
s.label(335,326,f'① handover · median {fmt(x.handover.median())}',size=18.5,fill=RED,anchor='end',weight=700)
s.label(335,345,'Submit (valuation) → Receive (loan)',size=14.5,fill=RED,anchor='end',weight=500)
# recalc loop: Update top -> arc in corridor -> Prepare top? Prepare top has Create arrow; enter Prepare left-top
c,m=E[(U,Pc)]
s.path(f'M{95+20},{270-NH/2} C{95+20},150 {500},160 {760},160 S{945},175 {945},{270-NH/2-3}',RED,7)
s.label(480,148,f'② wait to recalculate · {int(c):,} loans · median {fmt(m)}',size=18.5,fill=RED,weight=700)
# row3
r3=A[11:15]
for i in range(3):
    a,b=r3[i],r3[i+1]; x1=P[a][0]+NW/2; x2=P[b][0]-NW/2-2; c,m=E[(a,b)]
    s.path(f'M{x1},560 L{x2},560',BLUE,wd(c),op=0.75)
s.path(f'M{875+NW/2},560 L{1034},560',BLUE,2.5); s.add(f'<circle cx="1050" cy="560" r="10" fill="none" stroke="{BLUE}" stroke-width="3"/><circle cx="1050" cy="560" r="5.5" fill="{BLUE}"/>')
# Update->Submit appr
s.path(f'M75,{270+NH/2} L75,{560-NH/2-4}',BLUE,wd(3877),op=0.75)
# Prepare->Submit appr: down then left in corridor y=480
c,m=E[(Pc,A[11])]
s.path(f'M985,{270+NH/2} L985,475 Q985,485 975,485 L160,485 Q150,485 150,495 L150,{560-NH/2-2}',BLUE,wd(c),op=0.75)
s.label(700,476,f'calculate once → approval · {int(c):,}',size=17)
# nodes
for a,(px,py) in P.items():
    nw=156 if a in r1 else NW
    v=a in ('Perform Property Valuation','Submit Valuation Result')
    s.add(f'<rect x="{px-nw/2}" y="{py-NH/2}" width="{nw}" height="{NH}" rx="9" fill="{LORANGE if v else LBLUE}" stroke="{ORANGE if v else BLUE}" stroke-width="2.4"/>')
    s.text(px,py-3,MAP[a],size=16.5,weight=600)
    s.text(px,py+16,f'{cnt[a]:,}',size=14.5,fill=INK2)
# legend
ly=612
s.add(f'<rect x="10" y="{ly-13}" width="26" height="15" rx="4" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2"/>'); s.text(44,ly,'Loan object',14,INK2,'start')
s.add(f'<rect x="180" y="{ly-13}" width="26" height="15" rx="4" fill="{LORANGE}" stroke="{ORANGE}" stroke-width="2"/>'); s.text(214,ly,'Valuation object',14,INK2,'start')
s.path(f'M400,{ly-5} L448,{ly-5}',GREY,3,dash='6 4',arrow=False); s.text(456,ly,'cross-object edge',14,INK2,'start')
s.text(1070,ly,'label: cases · median wait · width ∝ cases · edges < 2,500 hidden',14,INK2,'end')
open('figures/map.svg','w').write(s.svg())

s2=s.svg().replace('<svg ','<svg ',1)
