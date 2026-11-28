"""Charts on the poster (SVG into figures/), sized for a 4-column A1 layout."""
import pandas as pd, numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from common import *
SL='#3b4257'; G='#9aa3b5'; LG='#c9ceda'
plt.rcParams.update({'font.family':'Inter','font.size':15,'axes.edgecolor':'#c9ceda','axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','axes.linewidth':1.2,'xtick.major.size':0,'ytick.major.size':0,'axes.labelsize':15,'xtick.labelsize':15,'ytick.labelsize':14,'legend.fontsize':15})
W=4.7
def save(f,n): f.savefig(f'figures/v4_{n}.svg',transparent=True,bbox_inches='tight',pad_inches=0.05); f.savefig(f'figures/v4_{n}.png',dpi=60,bbox_inches='tight')
p=json.load(open('outputs/perf.json')); dec=json.load(open('outputs/b5.json'))['decomp']; c2=json.load(open('outputs/conf2.json')); L=pd.read_pickle('outputs/L.pkl')
# decomposition
order=['② wait to recalculate','① result handover','document collection','valuer queue','re-order gaps','other','valuer Perform→Submit']
names=['② wait to recalculate','① result handover','document collection','valuer queue','re-orders','other steps','valuer work']
vals=[dec[o] for o in order]; cols=[RED,RED,G,G,G,LG,G]
f,ax=plt.subplots(figsize=(3.0,2.25)); y=np.arange(len(vals))[::-1]
ax.barh(y,vals,color=cols,height=0.7)
for yi,v in zip(y,vals): ax.text(v+0.008,yi,f'{v:.0%}' if v>=0.01 else '<1%',va='center',color=INK,weight=700 if v>0.2 else 400)
ax.set_yticks(y); ax.set_yticklabels(names); ax.set_xlim(0,0.47); ax.xaxis.set_visible(False); ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False)
for t,c in zip(ax.get_yticklabels(),cols): t.set_color(RED if c==RED else INK); t.set_fontweight(700 if c==RED else 400)
save(f,'v3_decomp')
# weekday
f,ax=plt.subplots(figsize=(W,1.65)); wd=['Mon','Tue','Wed','Thu','Fri']; xx=np.arange(5); bw=0.36
ax.bar(xx-bw/2-0.02,p['submit_wd'],bw,color=ORANGE,label='valuer submits')
ax.bar(xx+bw/2+0.02,p['recv_wd'],bw,color=SL,label='loan receives')
ax.set_xticks(xx); ax.set_xticklabels(wd); ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0,decimals=0)); ax.set_ylim(0,0.56); ax.set_yticks([0,0.25,0.5])
ax.text(0+bw/2+0.02,0.495,'48%',ha='center',weight=700,color=INK)
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True); ax.legend(frameon=False,loc='lower center',bbox_to_anchor=(0.5,0.98),ncol=2)
save(f,'v3_weekday')
# ECDF
f,ax=plt.subplots(figsize=(W,2.7))
for m,c,n in [(False,SL,'no recalculation'),(True,RED,'recalculates')]:
    v=np.sort(L[L.loop==m].tty.values); ax.plot(v,np.arange(1,len(v)+1)/len(v),color=c,lw=3.2,label=f'{n} ({len(v):,})')
ax.axvline(25,color=INK,lw=1.5,ls=(0,(5,4))); ax.text(23.5,0.9,'target',ha='right',fontsize=14,color=INK)
ax.set_xlim(0,100); ax.set_ylim(0,1.0); ax.set_xlabel('Time-to-Yes (days)'); ax.set_ylabel('share of loans')
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0)); ax.set_yticks([0,0.25,0.5,0.75,1])
ax.grid(color=GRID,lw=1); ax.set_axisbelow(True); ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(-0.02,1.0),ncol=1)
save(f,'v3_ecdf')
# conformance bars: days only, % in tick labels
f,ax=plt.subplots(figsize=(W,2.6))
grp=[('documented\nto-be',c2['to-be']),('"calculate\nonce"',c2['calc-once'])]
pos=[0,0.95,2.4,3.35]; i=0; ticks=[]
for gname,d in grp:
    for lab,v,sh,col in [('fits',d['tty_fit_med'],d['fit_share'],SL),("doesn't",d['tty_nonfit_med'],1-d['fit_share'],LG)]:
        ax.bar(pos[i],v,0.78,color=col); ax.text(pos[i],v+1.2,f'{v:.0f} d',ha='center',weight=700,color=INK)
        ticks.append(lab); ax.annotate(f'{sh:.0%}',(pos[i],-0.2),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=14,color=INK2); i+=1
ax.set_xticks(pos); ax.set_xticklabels(ticks,fontsize=14)
ax.annotate('of loans:',(-0.62,-0.2),xycoords=('data','axes fraction'),ha='right',va='top',fontsize=14,color=INK2)
for xg,(gname,_) in zip([0.45,2.75],grp): ax.annotate(gname,(xg,-0.34),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=15,weight=600,color=INK,linespacing=1.1)
ax.axhline(25,color=INK,lw=1.4,ls=(0,(5,4))); ax.text(3.85,26,'target',ha='right',fontsize=14)
ax.set_ylim(0,62); ax.set_xlim(-0.55,3.85); ax.set_ylabel('median Time-to-Yes (d)'); ax.set_yticks([0,20,40,60])
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True)
save(f,'v3_conf')
# what-if: days in bars, % on target as separate row
w=p['whatif_poster']
if w is None:
    wc={'today':L.tty,'push result':L.tty-L.hs,'calc once':L.tty-L.rs,'both':L.tty-L.hs-L.rs}; w={k:dict(median=float(v.median()),on_target=float((v<=25).mean())) for k,v in wc.items()}
keys=['today','push result','calc once','both']; nm=['today','push\nresult','calc.\nonce','both']
f,ax=plt.subplots(figsize=(5.2,2.15)); xx=np.arange(4)
ax.bar(xx,[w[k]['median'] for k in keys],0.66,color=[LG,G,G,SL])
for xi,k in zip(xx,keys): ax.text(xi,w[k]['median']+1,f"{w[k]['median']:.0f} d",ha='center',weight=700,color=INK)
ax.axhline(25,color=INK,lw=1.4,ls=(0,(5,4))); ax.text(3.45,26,'target',ha='right',fontsize=14)
ax.set_xticks(xx); ax.set_xticklabels(nm,fontsize=14)
for xi,k in zip(xx,keys): ax.annotate(f"{w[k]['on_target']:.0%}",(xi,-0.3),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=15,weight=700,color=INK)
ax.annotate('on target:',(-0.5,-0.3),xycoords=('data','axes fraction'),ha='right',va='top',fontsize=14,color=INK2)
ax.set_ylabel('median Time-to-Yes (d)'); ax.set_ylim(0,48); ax.set_yticks([0,20,40])
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True)
save(f,'v3_whatif')


# noise sweep
sw=json.load(open('outputs/sweep.json'))
f,ax=plt.subplots(figsize=(W,1.7)); nt=[r['nt'] for r in sw]
ax.plot(nt,[r['fit'] for r in sw],color=SL,lw=2.6,marker='o',ms=6,label='fitness')
ax.plot(nt,[r['prec'] for r in sw],color=G,lw=2.6,marker='s',ms=6,label='precision')
ax.axvline(0.2,color=INK,lw=1.4,ls=(0,(5,4))); ax.text(0.215,0.45,'chosen: 0.2',fontsize=14,weight=600,color=INK)
ax.set_xlabel('Inductive Miner noise threshold'); ax.set_ylim(0.4,1.05); ax.set_xticks([0,0.1,0.2,0.3,0.4,0.5]); ax.set_yticks([0.4,0.6,0.8,1.0])
ax.grid(color=GRID,lw=1); ax.set_axisbelow(True); ax.text(0.33,0.94,'fitness',ha='left',va='top',fontsize=14,color=SL,weight=600); ax.text(0.33,0.68,'precision',ha='left',va='top',fontsize=14,color=G,weight=600)
save(f,'sweep')
# funnel
g=pd.read_pickle('outputs/procg.pkl'); p0=L.loop.mean()
f,ax=plt.subplots(figsize=(W,2.7)); nn=np.linspace(4,700,300)
for z,ls in [(1.96,(0,(5,4))),(3.09,'-')]:
    se=np.sqrt(p0*(1-p0)/nn); ax.plot(nn,p0+z*se,color=G,lw=1.4,ls=ls); ax.plot(nn,p0-z*se,color=G,lw=1.4,ls=ls)
se=np.sqrt(p0*(1-p0)/g['size']); out=(g['mean']-p0).abs()>1.96*se
ax.scatter(g['size'][~out],g['mean'][~out],s=30,facecolor='white',edgecolor=SL,linewidth=1.3,zorder=3)
ax.scatter(g['size'][out],g['mean'][out],s=38,color=SL,zorder=4)
ax.axhline(p0,color=INK,lw=1.1)
ax.set_xscale('log'); ax.set_xticks([5,10,25,50,100,250,500]); ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
ax.set_ylim(0.2,0.95); ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0,decimals=0)); ax.set_yticks([0.25,0.5,0.75])
ax.set_xlabel('loans handled by processor'); ax.set_ylabel('recalculation rate')
ax.grid(color=GRID,lw=1); ax.set_axisbelow(True)
save(f,'funnel')
