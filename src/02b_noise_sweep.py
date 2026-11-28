"""Inductive Miner noise-threshold sweep (0 - 0.5) used to justify IMf 0.2.
"""
import pandas as pd, numpy as np, pm4py, json, warnings; warnings.filterwarnings('ignore')
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
log=pm4py.format_dataframe(le.copy(),case_id='loan_case_id',activity_key='activity',timestamp_key='timestamp')
res=[]
for nt in [0,0.05,0.1,0.15,0.2,0.3,0.4,0.5]:
    n,i,f=pm4py.discover_petri_net_inductive(log,noise_threshold=nt)
    fit=pm4py.fitness_token_based_replay(log,n,i,f)['log_fitness']; pr=pm4py.precision_token_based_replay(log,n,i,f)
    res.append(dict(nt=nt,fit=fit,prec=pr,f1=2*fit*pr/(fit+pr),T=len(n.transitions),tau=sum(t.label is None for t in n.transitions)))
    print(res[-1],flush=True)
json.dump(res,open('outputs/sweep.json','w'),indent=1)
# does IMf 0.2 contain the loop? check tree
tree=pm4py.discover_process_tree_inductive(log,noise_threshold=0.2); print(tree)
