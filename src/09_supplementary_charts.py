"""Supporting charts that are not on the poster (noise sweep, funnel plot, dotted chart,
earlier chart versions). Written to figures/supplementary/.
"""
import pandas as pd, numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from common import *
plt.rcParams.update({'font.family':'Inter','font.size':11.5,'axes.edgecolor':'#c9ceda','axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','axes.titlesize':14,'axes.titleweight':600,'axes.titlecolor':INK,'axes.titlelocation':'left','axes.linewidth':1,'xtick.major.size':0,'ytick.major.size':0,'axes.labelsize':11.5})
W=4.15
d=json.load(open('outputs/disc.json')); p=json.load(open('outputs/perf.json'))
def save(f,n): f.savefig(f'figures/supplementary/{n}.svg',transparent=True,bbox_inches='tight',pad_inches=0.04); f.savefig(f'figures/supplementary/{n}.png',dpi=70,bbox_inches='tight')
# 1 noise sweep
sw=json.load(open('outputs/sweep.json'))
f,ax=plt.subplots(figsize=(W,1.9))
nt=[r['nt'] for r in sw]
ax.plot(nt,[r['fit'] for r in sw],color=INK,lw=2.2,marker='o',ms=5,label='fitness')
ax.plot(nt,[r['prec'] for r in sw],color=AQUA,lw=2.2,marker='s',ms=5,label='precision')
ax.axvline(0.2,color=RED,lw=1.3,ls=(0,(4,3))); ax.text(0.215,0.86,'chosen 0.2',color=RED,fontsize=11,weight=600)
ax.set_xlabel('IM noise threshold'); ax.set_ylim(0.4,1.04); ax.set_xticks([0,0.1,0.2,0.3,0.4,0.5])
ax.grid(color=GRID,lw=0.8); ax.set_axisbelow(True); ax.legend(frameon=False,fontsize=11,loc='lower right')
save(f,'sweep')
# 2 ECDF TTY
L=pd.read_pickle('outputs/L.pkl')
f,ax=plt.subplots(figsize=(W,2.7))
for m,c,n in [(False,'#3b4257','once'),(True,RED,'loop')]:
    v=np.sort(L[L.loop==m].tty.values); ax.plot(v,np.arange(1,len(v)+1)/len(v),color=c,lw=2.5,label=f'{n} ({len(v):,})')
ax.axvline(25,color=INK,lw=1.2,ls=(0,(4,3))); ax.text(26.5,0.93,'target',fontsize=11,color=INK)
ax.set_xlim(0,110); ax.set_ylim(0,1.0); ax.set_xlabel('Time-to-Yes (days)'); ax.set_ylabel('share of loans ≤ x')
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
ax.grid(color=GRID,lw=0.8); ax.set_axisbelow(True); ax.legend(frameon=False,fontsize=11.5,loc='lower right',bbox_to_anchor=(1.03,0.08))
save(f,'ecdf')
# 3 waiting decomposition (exact partition)
dec=json.load(open('outputs/b5.json'))['decomp']
order=['② wait to recalculate','① result handover','document collection','other','valuer queue','re-order gaps','valuer Perform→Submit']
names=['② wait to recalculate','① result handover','document collection','other edges','valuer queue','re-order gaps','Perform → Submit']
vals=[dec[o] for o in order]; cols=[RED,RED,'#9aa3b5','#c9ceda','#9aa3b5','#9aa3b5',ORANGE]
f,ax=plt.subplots(figsize=(W*0.62,1.85))
y=np.arange(len(vals))[::-1]
ax.barh(y,vals,color=cols,height=0.66)
for yi,v in zip(y,vals): ax.text(v+0.006,yi,f'{v:.0%}' if v>=0.01 else '<1%',va='center',fontsize=11.5,color=INK,weight=600 if v>0.2 else 400)
ax.set_yticks(y); ax.set_yticklabels(names,fontsize=11.5); ax.set_xlim(0,0.46); ax.xaxis.set_visible(False); ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False)
save(f,'decomp')
# 4 dotted chart
le=pd.read_csv('data/loan_events.csv',parse_dates=['timestamp'])
rng=np.random.default_rng(7); ids=rng.choice(L.index.values,350,replace=False)
s=le[le.loan_case_id.isin(ids)].copy(); st=s.groupby('loan_case_id').timestamp.transform('min'); s['rel']=(s.timestamp-st).dt.total_seconds()/86400
rank=L.loc[ids].tty.rank(method='first'); s['y']=s.loan_case_id.map(rank)
grp={'Financing Request Received':'intake','Initiate Case in Scoutz360':'intake','Collect Customer and Financial Documentation':'intake','Update Customer Information':'intake','Create Loan Case and Register Financing Details':'intake','Prepare Initial Financing Calculation':'calculate','Order Property Valuation in Vurderingsbestilling':'order valuation','Receive Valuation Result':'receive result','Update Loan Case with Valuation and LTV':'receive result','Submit Loan Case for Approval':'approve & close','Credit Approval Completed':'approve & close','Finalize Financing Calculation and Recommendation':'approve & close','Loan Recommendation Completed':'approve & close'}
s['g']=s.activity.map(grp)
gc={'intake':'#b5bccb','calculate':'#6a4ce2','order valuation':'#f2a600','receive result':AQUA,'approve & close':'#1c2333'}
f,ax=plt.subplots(figsize=(W,3.1))
for g_,c in gc.items():
    q=s[s.g==g_]; ax.scatter(q.rel,q.y,s=7,color=c,label=g_,lw=0,alpha=0.9)
ax.axvline(25,color=INK,lw=1.2,ls=(0,(4,3))); ax.text(25.8,6,'target',fontsize=11)
ax.set_xlim(0,100); ax.set_ylim(0,352); ax.set_xlabel('days since financing request'); ax.set_ylabel('loans, sorted by Time-to-Yes')
ax.set_yticks([]); ax.legend(frameon=True,facecolor='white',edgecolor='none',framealpha=0.92,fontsize=10,loc='lower right',markerscale=2.6,handletextpad=0.1,labelspacing=0.3,borderpad=0.3)
save(f,'dotted')
# 5 weekday
f,ax=plt.subplots(figsize=(W,1.7))
wd=['Mon','Tue','Wed','Thu','Fri']; xx=np.arange(5); bw=0.26
for i,(k,c,n) in enumerate([('submit_wd',ORANGE,'valuer submits'),('recv_wd',BLUE,'loan receives'),('recalc_wd',RED,'recalculation')]):
    ax.bar(xx+(i-1)*(bw+0.02),p[k],bw,color=c,label=n)
ax.set_xticks(xx); ax.set_xticklabels(wd); ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0,decimals=0)); ax.set_ylim(0,0.55)
ax.grid(axis='y',color=GRID,lw=0.8); ax.set_axisbelow(True); ax.legend(frameon=False,fontsize=11,loc='upper right')
ax.text(0,0.495,'48%',fontsize=11,color=INK,weight=600,ha='center'); 
save(f,'weekday')
# 6 funnel plot
g=pd.read_pickle('outputs/procg.pkl'); p0=L.loop.mean()
f,ax=plt.subplots(figsize=(W*0.9,2.5))
nn=np.linspace(4,700,300)
for z,ls,lab in [(1.96,(0,(4,3)),'95% limits'),(3.09,'-','99.8% limits')]:
    se=np.sqrt(p0*(1-p0)/nn); ax.plot(nn,p0+z*se,color='#8a93a8',lw=1.2,ls=ls,label=lab); ax.plot(nn,p0-z*se,color='#8a93a8',lw=1.2,ls=ls)
se=np.sqrt(p0*(1-p0)/g['size']); out=(g['mean']-p0).abs()>1.96*se
ax.scatter(g['size'][~out],g['mean'][~out],s=26,color='#3b4257',alpha=0.8,edgecolor='white',linewidth=0.6,zorder=3,label='processor')
ax.scatter(g['size'][out],g['mean'][out],s=34,color=RED,edgecolor='white',linewidth=0.6,zorder=4,label='outside 95%')
ax.axhline(p0,color=INK,lw=1); ax.text(4.5,p0+0.012,f'mean {p0:.0%}',ha='left',fontsize=10.5)
ax.set_xscale('log'); ax.set_xticks([5,10,25,50,100,250,500]); ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
ax.set_ylim(0.2,0.95); ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0,decimals=0))
ax.set_xlabel('loans handled by processor (log scale)'); ax.set_ylabel('loop rate')
ax.grid(color=GRID,lw=0.8); ax.set_axisbelow(True); ax.legend(frameon=False,fontsize=10.5,loc='upper center',bbox_to_anchor=(0.5,-0.28),ncol=2,columnspacing=1.0,handletextpad=0.3)
save(f,'funnel')
# 7 what-if
_w=p['whatif_poster']; wi=[('today',_w['today']['median'],_w['today']['on_target']),('push\nresult',_w['push result']['median'],_w['push result']['on_target']),('calc.\nonce',_w['calc once']['median'],_w['calc once']['on_target']),('both',_w['both']['median'],_w['both']['on_target'])]
f,ax=plt.subplots(figsize=(W,2.0))
xx=np.arange(4); cols=['#9aa3b5',BLUE,BLUE,AQUA]
ax.bar(xx,[w[1] for w in wi],color=cols,width=0.62)
for xi,w in zip(xx,wi): ax.text(xi,w[1]+1,f'{w[1]:.1f} d',ha='center',fontsize=11.5,weight=600,color=INK); ax.text(xi,2.5,f'{w[2]:.0%}',ha='center',fontsize=11,color='white',weight=700)
ax.axhline(25,color=INK,lw=1.2,ls=(0,(4,3))); ax.text(3.42,26,'target',fontsize=11.5,ha='right')
ax.set_xticks(xx); ax.set_xticklabels([w[0] for w in wi],fontsize=11); ax.set_ylabel('median Time-to-Yes (d)'); ax.set_ylim(0,48)
ax.grid(axis='y',color=GRID,lw=0.8); ax.set_axisbelow(True)
save(f,'whatif')
print('done')
# 9 conformance bars
c2=json.load(open('outputs/conf2.json'))
f,ax=plt.subplots(figsize=(W,2.25))
groups=[('Documented to-be\n(loop allowed)',c2['to-be']),('Calculate once\n(loop removed)',c2['calc-once'])]
xx=np.arange(2); bw=0.34
for i,(nm,d) in enumerate(groups):
    for j,(lab,v,sh,col) in enumerate([('fit',d['tty_fit_med'],d['fit_share'],AQUA),('not fit',d['tty_nonfit_med'],1-d['fit_share'],'#9aa3b5')]):
        x=xx[i]+(j-0.5)*(bw+0.04)
        ax.bar(x,v,bw,color=col,label=lab if i==0 else None)
        ax.text(x,v+1,f'{v:.1f} d',ha='center',fontsize=11.5,weight=600,color=INK)
        ax.text(x,2.5,f'{sh:.0%}',ha='center',fontsize=11,color='white',weight=700)
ax.axhline(25,color=INK,lw=1.1,ls=(0,(4,3))); ax.set_xlim(-0.5,1.85); ax.text(1.83,26,'target',fontsize=10.5,ha='right')
ax.set_xticks(xx); ax.set_xticklabels([g[0] for g in groups],fontsize=11.5); ax.set_ylabel('median Time-to-Yes (d)'); ax.set_ylim(0,62)
ax.grid(axis='y',color=GRID,lw=0.8); ax.set_axisbelow(True); ax.legend(frameon=False,fontsize=11,loc='lower center',ncol=2,bbox_to_anchor=(0.5,0.98))
save(f,'confbars')
