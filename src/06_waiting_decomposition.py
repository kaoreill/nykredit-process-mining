"""Exact partition of each loan's timeline into waiting categories (no double counting
of Order -> Receive), plus what-if diagnostics.
"""
import pandas as pd, numpy as np, json
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
ve=pd.read_csv('data/valuation_events.csv',parse_dates=['timestamp'])
L=pd.read_pickle('outputs/L.pkl')
O='Order Property Valuation in Vurderingsbestilling'; R='Receive Valuation Result'; U='Update Loan Case with Valuation and LTV'; P='Prepare Initial Financing Calculation'
g=le.groupby('loan_case_id'); le['nxt']=g.activity.shift(-1); le['nts']=g.timestamp.shift(-1); le['nrel']=g.related_valuation_case_id.shift(-1)
le['dt']=(le.nts-le.timestamp).dt.total_seconds()/86400
perf=ve[ve.activity=='Perform Property Valuation'].groupby('valuation_case_id').timestamp.min()
sub=ve[ve.activity=='Submit Valuation Result'].groupby('valuation_case_id').timestamp.max()
cat=pd.Series(0.0,index=['② wait to recalculate','① result handover','valuer queue','valuer Perform→Submit','re-order gaps','document collection','other'])
e=le.dropna(subset=['nxt'])
# vectorised
rec=e[(e.activity==O)&(e.nxt==R)].copy()
a=rec.timestamp; b=rec.nts; pv=rec.nrel.map(perf); sv=rec.nrel.map(sub)
cp=pv.clip(lower=a,upper=b); cs=sv.clip(lower=a,upper=b)
q=(cp-a).dt.total_seconds()/86400; w=(cs-cp).dt.total_seconds()/86400; h=(b-cs).dt.total_seconds()/86400
cat['valuer queue']=q.sum(); cat['valuer Perform→Submit']=w.sum(); cat['① result handover']=h.sum()
e2=e.copy(); e2['first_next_calc']=False
rc=e[(e.nxt==P)]; prior=le[le.activity==P].groupby('loan_case_id').timestamp.min()
rc=rc[rc.nts>rc.loan_case_id.map(prior)]
cat['② wait to recalculate']=rc.dt.sum()
cat['re-order gaps']=e[(e.activity==O)&(e.nxt==O)].dt.sum()
cat['document collection']=e[e.activity=='Initiate Case in Scoutz360'].dt.sum()
tot=e.dt.sum(); cat['other']=tot-cat.drop('other').sum()
sh=(cat/tot); print(sh.round(4).to_dict())
out={'decomp':sh.to_dict()}
# what-if explanations
x=pd.read_pickle('outputs/x.pkl')
L['calc_once']=L.tty-L.rs
for grp,msk in [('loop',L.loop),('once',~L.loop)]:
    print(grp,'actual med',L[msk].tty.median(),'after calc-once cap',L[msk].calc_once.median(),'on-target after',(L[msk].calc_once<=25).mean(), 'after push',(L[msk].tty-L[msk].hs)[...].median() if False else (L[msk].tty-L[msk].hs).median())
out['once_ontarget']=float((L[~L.loop].tty<=25).mean())
out['loop_capped_med']=float(L[L.loop].calc_once.median()); out['loop_actual_med']=float(L[L.loop].tty.median())
# why loop-capped < once actual? compare loop loans' non-recalc time: tty - recalc wait
rw=le[(le.activity==U)&(le.nxt==P)].groupby('loan_case_id').dt.sum()
L['rw']=rw.reindex(L.index).fillna(0)
print('loop loans tty minus full recalc wait median', (L[L.loop].tty-L[L.loop].rw).median())
# once loans: what makes them 33.9? share of their waiting
eo=e[e.loan_case_id.isin(L[~L.loop].index)]
print('once loans top edges', (eo.groupby(['activity','nxt']).dt.sum()/eo.dt.sum()).sort_values(ascending=False).head(5).round(3).to_dict())
# push only helps all loans; calc once only 56%
print('push on-target loop/once', ((L.tty-L.hs)[L.loop]<=25).mean(), ((L.tty-L.hs)[~L.loop]<=25).mean())
print('calc on-target loop/once', (L.calc_once[L.loop]<=25).mean(), (L.calc_once[~L.loop]<=25).mean())
json.dump(out,open('outputs/b5.json','w'),indent=1,default=float)
