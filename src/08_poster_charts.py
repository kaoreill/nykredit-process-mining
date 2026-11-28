"""Charts on the poster (SVG into figures/), sized for A1: text is at least 16-18 pt when printed."""
import pandas as pd, numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from common import *
SL='#3b4257'; G='#9aa3b5'; LG='#c9ceda'
plt.rcParams.update({'font.family':'Inter','font.size':18,'axes.edgecolor':'#c9ceda','axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','axes.linewidth':1.2,'xtick.major.size':0,'ytick.major.size':0,'axes.labelsize':18,'xtick.labelsize':18,'ytick.labelsize':17,'legend.fontsize':18})
W=6.4
def save(f,n): f.savefig(f'figures/{n}.svg',transparent=True,bbox_inches='tight',pad_inches=0.05); f.savefig(f'figures/{n}.png',dpi=60,bbox_inches='tight')
p=json.load(open('outputs/perf.json')); dec=json.load(open('outputs/b5.json'))['decomp']; c2=json.load(open('outputs/conf2.json')); L=pd.read_pickle('outputs/L.pkl')
# decomposition
order=['② wait to recalculate','① result handover','document collection','valuer queue','re-order gaps','other','valuer Perform→Submit']
names=['② wait to recalculate','① result handover','document collection','valuer queue','re-orders','other steps','valuer work']
vals=[dec[o] for o in order]; cols=[RED,RED,G,G,G,LG,G]
f,ax=plt.subplots(figsize=(4.0,3.0)); y=np.arange(len(vals))[::-1]
ax.barh(y,vals,color=cols,height=0.7)
for yi,v in zip(y,vals): ax.text(v+0.008,yi,f'{v:.0%}' if v>=0.01 else '<1%',va='center',color=INK,weight=700 if v>0.2 else 400)
ax.set_yticks(y); ax.set_yticklabels(names); ax.set_xlim(0,0.47); ax.xaxis.set_visible(False); ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False)
for t,c in zip(ax.get_yticklabels(),cols): t.set_color(RED if c==RED else INK); t.set_fontweight(700 if c==RED else 400)
save(f,'v3_decomp')
# weekday
f,ax=plt.subplots(figsize=(W,2.3)); wd=['Mon','Tue','Wed','Thu','Fri']; xx=np.arange(5); bw=0.36
ax.bar(xx-bw/2-0.02,p['submit_wd'],bw,color=ORANGE,label='valuer submits')
ax.bar(xx+bw/2+0.02,p['recv_wd'],bw,color=SL,label='loan receives')
ax.set_xticks(xx); ax.set_xticklabels(wd); ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0,decimals=0)); ax.set_ylim(0,0.56); ax.set_yticks([0,0.25,0.5])
ax.text(0+bw/2+0.02,0.495,'48%',ha='center',weight=700,color=INK)
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True); ax.legend(frameon=False,loc='upper right')
save(f,'v3_weekday')
# ECDF
f,ax=plt.subplots(figsize=(W,3.3))
for m,c,n in [(False,SL,'no recalculation'),(True,RED,'recalculates')]:
    v=np.sort(L[L.loop==m].tty.values); ax.plot(v,np.arange(1,len(v)+1)/len(v),color=c,lw=3.2,label=f'{n} ({len(v):,})')
ax.axvline(25,color=INK,lw=1.5,ls=(0,(5,4))); ax.text(23.5,0.9,'target',ha='right',fontsize=17,color=INK)
ax.set_xlim(0,100); ax.set_ylim(0,1.0); ax.set_xlabel('Time-to-Yes (days)'); ax.set_ylabel('share of loans')
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0)); ax.set_yticks([0,0.25,0.5,0.75,1])
ax.grid(color=GRID,lw=1); ax.set_axisbelow(True); ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(-0.02,1.0),ncol=1)
save(f,'v3_ecdf')
# conformance bars: days only, % in tick labels
f,ax=plt.subplots(figsize=(W,3.2))
grp=[('documented\nto-be',c2['to-be']),('"calculate\nonce"',c2['calc-once'])]
pos=[0,0.95,2.4,3.35]; i=0; ticks=[]
for gname,d in grp:
    for lab,v,sh,col in [('fits',d['tty_fit_med'],d['fit_share'],SL),("doesn't",d['tty_nonfit_med'],1-d['fit_share'],LG)]:
        ax.bar(pos[i],v,0.78,color=col); ax.text(pos[i],v+1.2,f'{v:.0f} d',ha='center',weight=700,color=INK)
        ticks.append(lab); ax.annotate(f'{sh:.0%}',(pos[i],-0.2),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=17,color=INK2); i+=1
ax.set_xticks(pos); ax.set_xticklabels(ticks,fontsize=17)
ax.annotate('of loans:',(-0.62,-0.2),xycoords=('data','axes fraction'),ha='right',va='top',fontsize=16,color=INK2)
for xg,(gname,_) in zip([0.45,2.75],grp): ax.annotate(gname,(xg,-0.34),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=18,weight=600,color=INK,linespacing=1.1)
ax.axhline(25,color=INK,lw=1.4,ls=(0,(5,4))); ax.text(3.85,26,'target',ha='right',fontsize=16)
ax.set_ylim(0,62); ax.set_xlim(-0.55,3.85); ax.set_ylabel('median Time-to-Yes (d)'); ax.set_yticks([0,20,40,60])
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True)
save(f,'v3_conf')
# what-if: days in bars, % on target as separate row
w=p['whatif_poster']
if w is None:
    wc={'today':L.tty,'push result':L.tty-L.hs,'calc once':L.tty-L.rs,'both':L.tty-L.hs-L.rs}; w={k:dict(median=float(v.median()),on_target=float((v<=25).mean())) for k,v in wc.items()}
keys=['today','push result','calc once','both']; nm=['today','push\nresult','calc.\nonce','both']
f,ax=plt.subplots(figsize=(W,2.6)); xx=np.arange(4)
ax.bar(xx,[w[k]['median'] for k in keys],0.66,color=[LG,G,G,SL])
for xi,k in zip(xx,keys): ax.text(xi,w[k]['median']+1,f"{w[k]['median']:.0f} d",ha='center',weight=700,color=INK)
ax.axhline(25,color=INK,lw=1.4,ls=(0,(5,4))); ax.text(3.45,26,'target',ha='right',fontsize=16)
ax.set_xticks(xx); ax.set_xticklabels(nm,fontsize=17)
for xi,k in zip(xx,keys): ax.annotate(f"{w[k]['on_target']:.0%}",(xi,-0.3),xycoords=('data','axes fraction'),ha='center',va='top',fontsize=18,weight=700,color=INK)
ax.annotate('on target:',(-0.5,-0.3),xycoords=('data','axes fraction'),ha='right',va='top',fontsize=16,color=INK2)
ax.set_ylabel('median Time-to-Yes (d)'); ax.set_ylim(0,48); ax.set_yticks([0,20,40])
ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True)
save(f,'v3_whatif')
print(w)
