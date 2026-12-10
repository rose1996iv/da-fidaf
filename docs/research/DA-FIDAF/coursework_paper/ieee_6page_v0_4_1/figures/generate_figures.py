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

fig,ax=plt.subplots(figsize=(7.0,3.4));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
ax.text(.22,.97,'CLIENTS: simulated gateways',ha='center',weight='bold',fontsize=8)
ax.text(.74,.97,'SERVER: coordination and aggregation',ha='center',weight='bold',fontsize=8)
ax.axvline(.48,color='#9aaab5',lw=.8,ls='--')
box(ax,(.02,.79),(.42,.12),'Non-IID streams + CompactMLP\nprequential evaluation using previous model')
box(ax,(.02,.59),(.42,.12),'Local PSI / Page–Hinkley\ndrift votes')
box(ax,(.02,.30),(.42,.17),'C3: current samples + frozen reservoir\nlocal replay adaptation → client updates')
box(ax,(.53,.75),(.27,.13),'Initial vote quorum\n≥ 3 candidates')
box(ax,(.53,.51),(.42,.16),'C1: geometry + validation-probe loss\ndrift damping + persistent risk')
box(ax,(.53,.30),(.27,.15),'C2: risk tiers, strikes\n≥ 3 full-weight accepts')
box(ax,(.53,.08),(.42,.14),'Hybrid aggregation → global commit\nbroadcast; reset accepted monitors')
box(ax,(.82,.76),(.15,.11),'Fail 1:\nhold model','#faeeee',6.5)
box(ax,(.82,.32),(.15,.11),'Fail 2:\nhold model','#faeeee',6.5)
arrow(ax,(.23,.79),(.23,.71));arrow(ax,(.44,.65),(.53,.815));arrow(ax,(.60,.75),(.44,.43));arrow(ax,(.44,.36),(.53,.56));arrow(ax,(.67,.51),(.67,.45));arrow(ax,(.67,.30),(.67,.22));arrow(ax,(.80,.815),(.82,.815));arrow(ax,(.80,.375),(.82,.375));arrow(ax,(.53,.14),(.02,.34),style='--',connection='arc3,rad=-.35')
ax.text(.485,.255,'dashed: failure / next-round feedback',fontsize=6.4,ha='center',color='#344f60')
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
fig,axs=plt.subplots(1,2,figsize=(7.0,2.1),sharey=True,layout='constrained')
for ax,win in zip(axs,['W1','W3']):
 for j,(arm,name) in enumerate(arms):
  vals=[groups[(win,s,arm)] for s in ('E6-S2','E6-S3','E6-S4','E6-S5')]
  assert all(len(v)==10 for v in vals)
  ax.plot(range(4),[np.mean(v) for v in vals],marker=['o','s','^','D','v'][j],markersize=3.3,linewidth=1,label=name)
 ax.set_xticks(range(4),['Label','Feature','Backdoor','Sign flip'],fontsize=7);ax.set_title(win,fontsize=9);ax.grid(axis='y',alpha=.25);ax.set_ylim(0,1);ax.tick_params(axis='y',labelsize=7)
axs[0].set_ylabel('Pre-adapt macro-F1 (mean, n=10)',fontsize=8)
axs[1].legend(fontsize=6,loc='lower right',ncol=2,frameon=False)
fig.savefig(out/'comparative_results.pdf');plt.close(fig)
