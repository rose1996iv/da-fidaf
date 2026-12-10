import csv
from os import environ
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['pdf.fonttype'] = 42
import matplotlib.pyplot as plt
source = Path(environ['DAFIDAF_GAP3_EVIDENCE_DIR']) / 'stage_b6_exp_gap3_paired_stats_holm.csv'
rows = list(csv.DictReader(source.open(newline='', encoding='utf-8')))
selected = sorted((r for r in rows if r['family'] in ('F2_E6_W1', 'F2_E6_W3')), key=lambda r: (r['window'], r['scenario_key']))
fig, ax = plt.subplots(figsize=(3.35, 2.55), layout='constrained')
for i, r in enumerate(selected):
    mean, lo, hi = (float(r[k]) for k in ('mean_diff', 'ci95_low', 'ci95_high'))
    ok = float(r['holm_p']) < .05 and r['mean_in_favorable_direction'] == 'True'
    ax.errorbar(mean, i, xerr=[[mean-lo],[hi-mean]], fmt='o' if ok else 's', markersize=3.8, capsize=2, color='#165d8a' if ok else '#555555', linewidth=1)
ax.axvline(0, color='black', linewidth=.7)
names = {'E6-S2':'label flip','E6-S3':'feature poison','E6-S4':'backdoor','E6-S5':'sign flip'}
ax.set_yticks(range(len(selected)), [f"{r['window']} {names[r['scenario_key']]}" for r in selected], fontsize=7)
ax.invert_yaxis(); ax.tick_params(axis='x', labelsize=7)
ax.set_xlabel('Full minus replay-only macro-F1 (nominal 95% CI)', fontsize=7)
ax.grid(axis='x', alpha=.2); ax.spines[['top','right']].set_visible(False)
fig.savefig(Path(__file__).with_name('paired_effects.pdf'))
