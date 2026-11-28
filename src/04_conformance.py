"""Alignment and token-replay conformance against two reference models:
the documented to-be (loop allowed) and "calculate once" (recalculation removed).
"""
import pandas as pd, numpy as np, pm4py, json, warnings, copy; warnings.filterwarnings('ignore')
from pm4py.objects.petri_net.obj import PetriNet, Marking
from pm4py.objects.petri_net.utils import petri_utils as pu
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
log=pm4py.format_dataframe(le.copy(),case_id='loan_case_id',activity_key='activity',timestamp_key='timestamp')
net,im,fm=pm4py.read_pnml('outputs/tobe.pnml')
# calculate-once model: remove recalc transition
n2,i2,f2=copy.deepcopy((net,im,fm))
t=[t for t in n2.transitions if t.name=='recalc'][0]; pu.remove_transition(n2,t)
pm4py.write_pnml(n2,i2,f2,'outputs/calconce.pnml')
out={}
L=pm4py.convert_to_event_log(log); ids=[t.attributes['concept:name'] for t in L]
g=le.groupby('loan_case_id'); tty=(g.timestamp.max()-g.timestamp.min()).dt.total_seconds()/86400
for nm,(n,i,f) in {'to-be':(net,im,fm),'calc-once':(n2,i2,f2)}.items():
    al=pm4py.conformance_diagnostics_alignments(L,n,i,f)
    conf=pd.Series([a['fitness']==1.0 for a in al],index=ids)
    tb=pm4py.conformance_diagnostics_token_based_replay(L,n,i,f)
    tconf=pd.Series([d['trace_is_fit'] for d in tb],index=ids)
    from collections import Counter
    lm=Counter(); lc_=Counter()
    for a in al:
        s=set()
        for (l,mm) in a['alignment']:
            if l!='>>' and mm=='>>': lm[l]+=1; s.add(l)
        for x in s: lc_[x]+=1
    if nm=='to-be': conf.to_csv('outputs/conform.csv')
    prec=pm4py.precision_alignments(L,n,i,f)
    out[nm]=dict(align_fit=float(np.mean([a['fitness'] for a in al])),fit_share=conf.mean(),tbr_fit_share=tconf.mean(),agree=(conf==tconf).mean(),
      tty_fit_med=tty[conf[conf].index].median(),tty_nonfit_med=tty[conf[~conf].index].median(),tty_fit_mean=tty[conf[conf].index].mean(),tty_nonfit_mean=tty[conf[~conf].index].mean(),
      ontarget_fit=float((tty[conf[conf].index]<=25).mean()),ontarget_nonfit=float((tty[conf[~conf].index]<=25).mean()),
      moves=lm.most_common(5),loans=lc_.most_common(5),align_prec=prec)
    print(nm,out[nm],flush=True)
json.dump(out,open('outputs/conf2.json','w'),indent=1,default=float)
