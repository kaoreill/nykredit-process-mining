"""Time-to-Yes, loop flag (= loan recalculates at least once), handover lags, weekday
batching, attribute tests and the what-if scenarios. Writes outputs/L.pkl and x.pkl.
"""
import pandas as pd, numpy as np, json, warnings; warnings.filterwarnings('ignore')
from scipy import stats
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
ve=pd.read_csv('data/valuation_events.csv',parse_dates=['timestamp'])
lc=pd.read_csv('data/loan_cases.csv'); vc=pd.read_csv('data/valuation_cases.csv',parse_dates=['valuation_requested_at'])
pr=pd.read_csv('data/properties.csv')
out={}
g=le.groupby('loan_case_id'); tty=(g.timestamp.max()-g.timestamp.min()).dt.total_seconds()/86400
le['next']=g.activity.shift(-1); le['dt']=(g.timestamp.shift(-1)-le.timestamp).dt.total_seconds()/86400
conf=pd.read_csv('outputs/conform.csv',index_col=0).iloc[:,0]
out['tty_conf_mean']=tty[conf[conf].index].mean(); out['tty_nonconf_mean']=tty[conf[~conf].index].mean()
# waiting decomposition: Order->Receive split into object-centric parts
R='Receive Valuation Result'; O='Order Property Valuation in Vurderingsbestilling'; U='Update Loan Case with Valuation and LTV'; Pc='Prepare Initial Financing Calculation'
tot=le.dt.sum()
recalc=le[(le.activity==U)&(le.next==Pc)].dt.sum()
ordrec=le[(le.activity==O)&(le.next==R)].dt.sum()
docs=le[(le.activity=='Initiate Case in Scoutz360')].dt.sum()
reord=le[(le.activity==O)&(le.next==O)].dt.sum()
# handover part: submit->receive for received valuations
r=le[le.activity==R][['loan_case_id','timestamp','related_valuation_case_id']]
s=ve[ve.activity=='Submit Valuation Result'][['valuation_case_id','timestamp']]
p=ve[ve.activity=='Perform Property Valuation'].groupby('valuation_case_id').timestamp.min().rename('perf')
x=r.merge(s,left_on='related_valuation_case_id',right_on='valuation_case_id',suffixes=('','_sub')).merge(vc[['valuation_case_id','valuation_requested_at','valuation_center','valuation_method','valuation_iteration','property_type']],on='valuation_case_id').merge(p,left_on='valuation_case_id',right_index=True)
x['handover']=(x.timestamp-x.timestamp_sub).dt.total_seconds()/86400
x['queue']=(x.perf-x.valuation_requested_at).dt.total_seconds()/86400
x['work']=(x.timestamp_sub-x.perf).dt.total_seconds()/86400
hand=x.handover.sum(); 
out['decomp']={'wait to recalculate':recalc/tot,'valuation handover (submit→receive)':hand/tot,'valuer queue (order→perform)':x.queue.sum()/tot,'valuer work (perform→submit)':x.work.sum()/tot,'document collection':docs/tot,'re-order gaps':reord/tot}
out['decomp']['other']=1-sum(out['decomp'].values())
out['handover_median']=x.handover.median(); out['work_median_min']=x.work.median()*1440; out['queue_median']=x.queue.median()
out['recalc_median']=le[(le.activity==U)&(le.next==Pc)].dt.median()
# handover by valuation centre
hc=x.groupby('valuation_center').handover.median(); out['handover_centre_range']=[hc.min(),hc.max()]
out['recv_monday']=(x.timestamp.dt.dayofweek==0).mean()
out['submit_wd']=s.timestamp.dt.dayofweek.value_counts(normalize=True).sort_index().tolist()
out['recv_wd']=x.timestamp.dt.dayofweek.value_counts(normalize=True).sort_index().tolist()
rc=le[le.activity==Pc]; rc=rc[rc.loan_case_id.duplicated()]  # recalcs = non-first Prepare
out['recalc_monday']=(rc.timestamp.dt.dayofweek==0).mean()
out['recalc_wd']=rc.timestamp.dt.dayofweek.value_counts(normalize=True).sort_index().tolist()
# SLA? skip. Unused valuations
used=set(r.related_valuation_case_id); out['unused_vals']=int((~vc.valuation_case_id.isin(used)).sum())
# loop flag = Update->Prepare edge
_c=le[le.activity==Pc].groupby('loan_case_id').size(); loopc=set(_c[_c>1].index)
L=lc.set_index('loan_case_id'); L['loop']=L.index.isin(loopc); L['tty']=tty
out['loop_rate']=L.loop.mean()
out['tty_loop']=L[L.loop].tty.median(); out['tty_noloop']=L[~L.loop].tty.median()
out['ontarget_loop']=int((L[L.loop].tty<=25).sum()); out['ontarget_noloop']=int((L[~L.loop].tty<=25).sum()); out['n_noloop']=int((~L.loop).sum()); out['n_loop']=int(L.loop.sum())
# processor = resource of first Update Loan
up=le[le.activity==U].groupby('loan_case_id').resource_id.first(); L['proc']=up
pc=L.groupby('proc').loop.agg(['mean','size']); pc=pc[pc['size']>=50]
out['proc_range']=[pc['mean'].min(),pc['mean'].max()]; out['n_proc']=len(pc)
ct=pd.crosstab(L.proc,L.loop); chi=stats.chi2_contingency(ct); out['proc_chi_p']=chi[1]
def cv(col):
    ct=pd.crosstab(L[col],L.loop); c2,p,_,_=stats.chi2_contingency(ct); n=ct.values.sum(); V=np.sqrt(c2/(n*(min(ct.shape)-1)))
    return dict(p=p,V=V,rates=L.groupby(col).loop.mean().round(3).to_dict())
L['bank_region']=L.banking_region
# LTV
L=L.merge(pr[['property_id','synthetic_property_value']],left_on='property_id',right_on='property_id',how='left').set_index(L.index)
L['ltv']=L.loan_amount/L.synthetic_property_value
L['size_q']=pd.qcut(L.loan_amount,5,labels=False); L['ltv_q']=pd.qcut(L.ltv,5,labels=False,duplicates='drop')
fv=vc.set_index('valuation_case_id'); L['vmethod']=L.property_valuation_case_id.map(fv.valuation_method)
out['factors']={c:cv(c) for c in ['proc','customer_segment','property_type','banking_region','banking_center','vmethod','size_q','ltv_q']}
out['centre_tty']=L.groupby('banking_center').tty.median().agg(['min','max']).tolist(); out['centres_on_target']=int((L.groupby('banking_center').tty.median()<=25).sum())
out['tty_median']=tty.median(); out['on_target']=(tty<=25).mean()
# segment TTY
out['tty_by_seg']=L.groupby('customer_segment').tty.median().round(1).to_dict(); out['tty_by_ptype']=L.groupby('property_type').tty.median().round(1).to_dict()
out['tty_by_region']=L.groupby('banking_region').tty.median().round(1).to_dict()
out['loop_by_proc']=pc['mean'].sort_values().round(3).tolist()
# what-if: cap handover at 2d (per received valuation) and recalc wait at 2d; reorders removed under push scenario
hsave=x.assign(s=(x.handover-2).clip(lower=0)).groupby('loan_case_id').s.sum()
_pr=le.groupby('loan_case_id').activity.shift(1); _pt=le.groupby('loan_case_id').timestamp.shift(1); _rc=le[(le.activity==Pc)&le.duplicated(['loan_case_id','activity'])].copy(); _rc['dt']=(_rc.timestamp-_pt.loc[_rc.index]).dt.total_seconds()/86400
rsave=_rc.assign(s=lambda d:(d.dt-2).clip(lower=0)).groupby('loan_case_id').s.sum()
ro=le[(le.activity==O)&(le.next==O)].groupby('loan_case_id').dt.sum()
L['hs']=hsave.reindex(L.index).fillna(0); L['rs']=rsave.reindex(L.index).fillna(0); L['ro']=ro.reindex(L.index).fillna(0)
wi={}
wi['today']=L.tty
wi['push result']=L.tty-L.hs-L.ro
wi['calc once']=L.tty-L.rs
wi['both']=L.tty-L.hs-L.ro-L.rs
out['whatif']={k:dict(median=float(v.median()),on_target=float((v<=25).mean())) for k,v in wi.items()}
# conservative what-if shown on the poster: re-orders left in place
wc={'today':L.tty,'push result':L.tty-L.hs,'calc once':L.tty-L.rs,'both':L.tty-L.hs-L.rs}
out['whatif_poster']={k:dict(median=float(v.median()),on_target=float((v<=25).mean())) for k,v in wc.items()}
json.dump(out,open('outputs/perf.json','w'),indent=1,default=float); print(json.dumps(out,indent=1,default=float))
L.to_pickle('outputs/L.pkl'); x.to_pickle('outputs/x.pkl')
