"""Verifies the to-be net: reachability graph, safeness, deadlocks, Woflan soundness,
and a 1,000-run token-game playout.
"""
import pandas as pd, numpy as np, pm4py, json, random, warnings; warnings.filterwarnings('ignore')
random.seed(0); np.random.seed(0)
from scipy import stats
from collections import Counter
net,im,fm=pm4py.read_pnml('outputs/tobe.pnml')
out={}
from pm4py.objects.petri_net.utils import reachability_graph
rg=reachability_graph.construct_reachability_graph(net,im)
out['rg_states']=len(rg.states); out['rg_arcs']=len(rg.transitions)
# safe: every marking has <=1 token per place; parse state names
from pm4py.objects.petri_net.utils.petri_utils import get_transition_by_name
from pm4py.objects.petri_net import semantics
# exhaustive marking exploration
seen=set(); stack=[im]; maxtok=0; dead=[]
while stack:
    m=stack.pop(); key=frozenset(m.items())
    if key in seen: continue
    seen.add(key); maxtok=max(maxtok,max(m.values()))
    en=semantics.enabled_transitions(net,m)
    if not en and m!=fm: dead.append(m)
    for t in en: stack.append(semantics.execute(t,net,m))
out['markings']=len(seen); out['max_tokens']=maxtok; out['deadlocks']=len(dead)
from pm4py.algo.analysis.woflan import algorithm as woflan
out['sound']=bool(woflan.apply(net,im,fm,parameters={'print_diagnostics':False}))
# token game: playout 1000 random runs
from pm4py.algo.simulation.playout.petri_net import algorithm as po
sim=po.apply(net,im,fm,parameters={'noTraces':1000},variant=po.Variants.BASIC_PLAYOUT)
v=Counter(tuple(e['concept:name'] for e in t) for t in sim)
out['playout_variants']=len(v); out['playout_counts']=sorted(v.values(),reverse=True)
# every transition can fire (quasi-live)
fired=set()
for t in sim:
    for e in t: fired.add(e['concept:name'])
out['all_visible_fired']=len(fired)
# liveness from all reachable markings final reachable: check option to complete
json.dump(out,open('outputs/verify.json','w'),indent=1); print(out)
