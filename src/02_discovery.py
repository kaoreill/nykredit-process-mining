"""Builds Nykredit's to-be model as a Petri net (15 places, 16 transitions) and benchmarks
Alpha, Heuristics, IM and IMf on the loan-flattened log (fitness, precision,
generalization, simplicity, Woflan soundness).
"""
import pandas as pd, numpy as np, pm4py, json, time
from pm4py.objects.petri_net.obj import PetriNet, Marking
from pm4py.objects.petri_net.utils import petri_utils as pu
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
log=pm4py.format_dataframe(le,case_id='loan_case_id',activity_key='activity',timestamp_key='timestamp')
res={}
# to-be model
A=['Financing Request Received','Initiate Case in Scoutz360','Collect Customer and Financial Documentation','Update Customer Information','Create Loan Case and Register Financing Details','Prepare Initial Financing Calculation','Order Property Valuation in Vurderingsbestilling','Receive Valuation Result','Update Loan Case with Valuation and LTV','RECALC','Submit Loan Case for Approval','Credit Approval Completed','Finalize Financing Calculation and Recommendation','Loan Recommendation Completed']
net=PetriNet('tobe'); P=[PetriNet.Place(f'p{i}') for i in range(15)]
for p in P: net.places.add(p)
def T(name,label):
    t=PetriNet.Transition(name,label); net.transitions.add(t); return t
i=0; k=0
while i<len(A):
    a=A[i]
    if a=='RECALC':
        t=T('recalc','Prepare Initial Financing Calculation'); pu.add_arc_from_to(P[k],t,net); pu.add_arc_from_to(t,P[k+1],net)
        s=T('skip_recalc',None); pu.add_arc_from_to(P[k],s,net); pu.add_arc_from_to(s,P[k+1],net); k+=1; i+=1; continue
    if a=='Submit Loan Case for Approval':
        t1=T('submit',a); t2=T('approve','Credit Approval Completed')
        pu.add_arc_from_to(P[k],t1,net); pu.add_arc_from_to(t1,P[k+1],net); pu.add_arc_from_to(P[k+1],t2,net); pu.add_arc_from_to(t2,P[k+2],net)
        s=T('skip_approval',None); pu.add_arc_from_to(P[k],s,net); pu.add_arc_from_to(s,P[k+2],net); k+=2; i+=2; continue
    t=T(f't{i}',a); pu.add_arc_from_to(P[k],t,net); pu.add_arc_from_to(t,P[k+1],net); k+=1; i+=1
im=Marking({P[0]:1}); fm=Marking({P[14]:1})
print('to-be places',len(net.places),'trans',len(net.transitions))
pm4py.write_pnml(net,im,fm,'outputs/tobe.pnml')
models={'to-be':(net,im,fm)}
t=time.time()
models['IM']=pm4py.discover_petri_net_inductive(log,noise_threshold=0.0)
models['IMf 0.2']=pm4py.discover_petri_net_inductive(log,noise_threshold=0.2)
models['Heuristics 0.9']=pm4py.discover_petri_net_heuristics(log,dependency_threshold=0.9)
models['Alpha']=pm4py.discover_petri_net_alpha(log)
from pm4py.algo.analysis.woflan import algorithm as woflan
from pm4py.algo.evaluation.generalization import algorithm as gen
from pm4py.algo.evaluation.simplicity import algorithm as simp
for k,(n,i_,f_) in models.items():
    fit=pm4py.fitness_token_based_replay(log,n,i_,f_)
    prec=pm4py.precision_token_based_replay(log,n,i_,f_)
    try: sound=woflan.apply(n,i_,f_,parameters={'print_diagnostics':False,'return_asap_when_not_sound':True})
    except Exception as e: sound=f'err {e}'
    g=gen.apply(log,n,i_,f_); s=simp.apply(n)
    res[k]=dict(fit=fit['log_fitness'],perc_fit=fit['perc_fit_traces'],prec=prec,gen=g,simp=s,sound=bool(sound),P=len(n.places),T=len(n.transitions),tau=sum(1 for t in n.transitions if t.label is None))
    print(k,res[k],flush=True)
    pm4py.write_pnml(n,i_,f_,f'outputs/model_{k.replace(" ","_")}.pnml')
json.dump(res,open('outputs/disc.json','w'),indent=1)
