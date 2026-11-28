"""Processor effect on the loop: funnel limits, overdispersion test, bias-corrected
Cramér's V, random-intercept logit (ICC) and a likelihood-ratio test.
"""
import pandas as pd, numpy as np, json, warnings; warnings.filterwarnings('ignore')
from scipy import stats
L=pd.read_pickle('outputs/L.pkl'); out={}
d=L.dropna(subset=['proc']).copy(); d['y']=d.loop.astype(int)
p0=d.y.mean(); g=d.groupby('proc').y.agg(['mean','size'])
out['n_proc']=len(g); out['size_range']=[int(g['size'].min()),int(g['size'].max())]
se=np.sqrt(p0*(1-p0)/g['size'])
out['out95']=int(((g['mean']-p0).abs()>1.96*se).sum()); out['out998']=int(((g['mean']-p0).abs()>3.09*se).sum())
out['exp95']=len(g)*0.05
# overdispersion chi2
chi=(((g['mean']-p0)/se)**2).sum(); out['disp_chi2']=chi; out['disp_df']=len(g)-1; out['disp_p']=stats.chi2.sf(chi,len(g)-1)
# null simulation of spread
rng=np.random.default_rng(1); sims=[]
for _ in range(2000):
    r=rng.binomial(g['size'],p0)/g['size']; sims.append((r.min(),r.max()))
sims=np.array(sims); out['null_min_med']=float(np.median(sims[:,0])); out['null_max_med']=float(np.median(sims[:,1]))
out['obs_min']=float(g['mean'].min()); out['obs_max']=float(g['mean'].max())
# bias-corrected Cramer's V (Bergsma 2013)
def vbc(x,y):
    ct=pd.crosstab(x,y); n=ct.values.sum(); c2=stats.chi2_contingency(ct,correction=False)[0]; r,k=ct.shape
    phi2=c2/n; phi2c=max(0,phi2-(k-1)*(r-1)/(n-1)); rc=r-(r-1)**2/(n-1); kc=k-(k-1)**2/(n-1)
    return float(np.sqrt(phi2c/min(kc-1,rc-1))), float(stats.chi2_contingency(ct)[1])
L['vm']=L.vmethod
fac={'proc':'processor','customer_segment':'customer segment','property_type':'property type','banking_center':'banking centre','banking_region':'region','vm':'valuation method','size_q':'loan size','ltv_q':'LTV'}
out['vbc']={v:vbc(L[k],L.loop) for k,v in fac.items()}
# mixed-effects logistic: random intercept processor, fixed: centre, segment, property type
import statsmodels.formula.api as smf
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
d2=d.copy()
md=BinomialBayesMixedGLM.from_formula('y ~ C(banking_center) + C(customer_segment) + C(property_type)',{'proc':'0 + C(proc)'},d2)
fit=md.fit_vb()
sd=float(np.exp(fit.vcp_mean[0])); out['re_sd']=sd
out['icc']=sd**2/(sd**2+np.pi**2/3)
# fixed-effect only GLM likelihood-ratio: processor vs centre (proc nested within centre)
m0=smf.logit('y ~ C(banking_center)+C(customer_segment)+C(property_type)',d2).fit(disp=0)
m1=smf.logit('y ~ C(proc)+C(customer_segment)+C(property_type)',d2).fit(disp=0)
lr=2*(m1.llf-m0.llf); dfd=m1.df_model-m0.df_model; out['lr']=lr; out['lr_df']=dfd; out['lr_p']=stats.chi2.sf(lr,dfd)
# odds-ratio range from random effects (5th-95th pct processor)
out['or_p5_p95']=float(np.exp(2*1.645*sd))
# segment effects controlling
print(json.dumps(out,indent=1,default=float))
json.dump(out,open('outputs/root.json','w'),indent=1,default=float)
g.to_pickle('outputs/procg.pkl')
