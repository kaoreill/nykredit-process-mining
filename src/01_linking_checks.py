"""Builds the object links (orders <-> valuations, results -> loans) and validates them:
1:1 join on (property_id, timestamp), re-order IDs, never-received valuations,
re-order timing, weekend events, loans skipping approval.
"""
import pandas as pd, numpy as np, json
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp']).sort_values(['loan_case_id','timestamp','event_id'])
ve=pd.read_csv('data/valuation_events.csv',parse_dates=['timestamp'])
lc=pd.read_csv('data/loan_cases.csv'); vc=pd.read_csv('data/valuation_cases.csv',parse_dates=['valuation_requested_at'])
O='Order Property Valuation in Vurderingsbestilling'; R='Receive Valuation Result'
o=le[le.activity==O].merge(lc[['loan_case_id','property_id']],on='loan_case_id')
m=o.merge(vc[['valuation_case_id','property_id','valuation_requested_at']],left_on=['property_id','timestamp'],right_on=['property_id','valuation_requested_at'],how='left')
print('orders',len(o),'matched rows',len(m),'unique vals',m.valuation_case_id.nunique(),'orders w/ >1 match',(m.groupby('event_id').size()>1).sum())
k=m.dropna(subset=['related_valuation_case_id']); print('id-bearing orders agree',(k.related_valuation_case_id==k.valuation_case_id).mean(), len(k))
print('vals per loan by join', m.groupby('loan_case_id').valuation_case_id.nunique().value_counts().to_dict())
r=le[le.activity==R]; print('receive events',len(r),'distinct vals received',r.related_valuation_case_id.nunique(),'never received',15078-r.related_valuation_case_id.nunique())
s=ve[ve.activity=='Submit Valuation Result'].set_index('valuation_case_id').timestamp
m=m.sort_values(['loan_case_id','timestamp']); m['prev_val']=m.groupby('loan_case_id').valuation_case_id.shift(1)
re=m.dropna(subset=['prev_val']).copy()
re['prev_sub']=re.prev_val.map(s)
rec=r.groupby('related_valuation_case_id').timestamp.min()
re['prev_rec']=re.prev_val.map(rec)
re['state']=np.where(re.prev_sub<=re.timestamp, np.where(re.prev_rec.notna()&(re.prev_rec<=re.timestamp),'received','submitted, waiting'),'not yet submitted')
print('reorders',len(re), re.state.value_counts(normalize=True).round(3).to_dict(), re.state.value_counts().to_dict())
w=(re.timestamp-re.prev_sub).dt.total_seconds()/86400; print('waiting days at reorder median', w[re.state=='submitted, waiting'].median())
print('loans with reorder', (m.groupby('loan_case_id').size()>1).sum())
for n,d in [('loan',le),('val',ve)]: print(n,'weekend events',(d.timestamp.dt.dayofweek>=5).sum())
g=le.groupby('loan_case_id').activity.apply(set)
skip=g[g.apply(lambda x:'Submit Loan Case for Approval' not in x)].index
print('skip approval',len(skip), lc.set_index('loan_case_id').loc[skip].case_status.value_counts().to_dict())
print('last activity',le.groupby('loan_case_id').activity.last().value_counts().to_dict())
m.to_pickle('outputs/orders.pkl')
