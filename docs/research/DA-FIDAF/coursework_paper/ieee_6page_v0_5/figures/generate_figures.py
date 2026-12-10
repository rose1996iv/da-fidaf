import json, glob
from os import environ
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'pdf.fonttype': 42, 'font.size': 8, 'font.family': 'DejaVu Sans'})
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

out = Path(__file__).parent
def box(ax, xy, wh, text, color='#edf4fa', fs=7):
    x,y=xy; w,h=wh
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.007,rounding_size=0.015',facecolor=color,edgecolor='#34566a',linewidth=.8))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,wrap=True)
def arrow(ax, a,b, style='-', color='#344f60', connection='arc3'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=8,linewidth=.9,linestyle=style,color=color,connectionstyle=connection))

fig,ax=plt.subplots(figsize=(7.0,3.8));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
ax.text(.22,.97,'CLIENTS: simulated gateways',ha='center',weight='bold',fontsize=8)
ax.text(.74,.97,'SERVER: coordination and aggregation',ha='center',weight='bold',fontsize=8)
ax.axvline(.48,color='#9aaab5',lw=.8,ls='--')
box(ax,(.02,.81),(.39,.10),'Non-IID streams + CompactMLP\nprequential evaluation: previous model')
box(ax,(.02,.66),(.39,.09),'Local PSI / Page–Hinkley votes')
box(ax,(.52,.66),(.27,.09),'Initial vote quorum ≥3')
box(ax,(.82,.66),(.15,.09),'No: hold','#faeeee',6.5)
box(ax,(.02,.48),(.39,.11),'C3: 32 current + 32 reservoir\nlocal adaptation, client updates')
box(ax,(.52,.34),(.45,.10),'C1: geometry + probe loss\ndrift damping, persistent risk')
box(ax,(.52,.20),(.27,.09),'C2 tiers and strikes\naccept quorum ≥3')
box(ax,(.82,.20),(.15,.09),'No: hold','#faeeee',6.5)
box(ax,(.52,.04),(.45,.10),'Hybrid aggregate + commit; broadcast\nreset accepted monitors')
arrow(ax,(.21,.81),(.21,.75));arrow(ax,(.41,.705),(.52,.705));arrow(ax,(.79,.705),(.82,.705));ax.text(.805,.73,'No',fontsize=6)
arrow(ax,(.58,.66),(.41,.56),connection='angle,angleA=270,angleB=0,rad=0');ax.text(.48,.61,'Yes',fontsize=6)
arrow(ax,(.41,.49),(.52,.39),connection='angle,angleA=270,angleB=180,rad=0');arrow(ax,(.65,.34),(.65,.29));arrow(ax,(.79,.245),(.82,.245));ax.text(.805,.27,'No',fontsize=6)
arrow(ax,(.65,.20),(.65,.14));ax.text(.67,.17,'Yes',fontsize=6)
ax.plot([.52,.005,.005,.21],[.08,.08,.94,.94],ls='--',lw=.8,color='#344f60');arrow(ax,(.21,.94),(.21,.91),style='--')
ax.text(.24,.20,'Dashed: next-round feedback',fontsize=6.5,ha='center')
fig.savefig(out/'architecture.pdf',bbox_inches='tight');plt.close(fig)

fig,ax=plt.subplots(figsize=(3.35,3.45));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
items=['ToN-IoT network data','W1 / W3 source windows; distinct strides','Temporal splits + train-only preprocessing','Non-IID partition + CompactMLP base FL','Synthetic drift + attack/control scenarios','Full framework and matched baselines','Prequential F1, forgetting, attribution','Matched seeds + window-specific Holm tests']
for i,t in enumerate(items):
    y=.90-i*.115;box(ax,(.04,y),(.92,.073),t,fs=7)
    if i: arrow(ax,(.5,y+.113),(.5,y+.075))
fig.savefig(out/'methodology_workflow.pdf',bbox_inches='tight');plt.close(fig)

root=Path(environ['DAFIDAF_GAP3_EVIDENCE_DIR']) / 'runs'
groups={}
for f in root.glob('*.json'):
    d=json.loads(f.read_text()); k=(d['window'],d['scenario_key'],d['arm_name']); groups.setdefault(k,[]).append(d['continual_metrics']['mean_r5_r10_pre_adapt_macro_f1'])
arms=[('static_no_adapt','Static'),('c3_only_no_c1_c2','Replay'),('c3_trimmed_mean_no_c1','Trimmed'),('c1_c2_no_c3_finetune','Fine-tune'),('full_dafidaf_c1_c2_c3','Full')]
fig,axs=plt.subplots(1,2,figsize=(7.0,2.6),sharey=True,layout='constrained')
for ax,win in zip(axs,['W1','W3']):
 for j,(arm,name) in enumerate(arms):
  vals=[groups[(win,s,arm)] for s in ('E6-S2','E6-S3','E6-S4','E6-S5')]
  assert all(len(v)==10 for v in vals)
  x=np.arange(4)+(j-2)*.14
  ax.errorbar(x,[np.mean(v) for v in vals],yerr=[np.std(v,ddof=1) for v in vals],fmt=['o','s','^','D','v'][j],markersize=3,elinewidth=.7,capsize=1.5,label=name)
 ax.set_xticks(range(4),['Label','Feature','Backdoor','Sign flip'],fontsize=7);ax.set_title(win,fontsize=9);ax.grid(axis='y',alpha=.25);ax.set_ylim(0,1.15);ax.tick_params(axis='y',labelsize=7)
axs[0].set_ylabel('Pre-adapt macro-F1 (mean, n=10)',fontsize=8)
axs[1].legend(fontsize=6,loc='lower right',ncol=2,frameon=False)
fig.savefig(out/'comparative_results.pdf');plt.close(fig)
