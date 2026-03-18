import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
from matplotlib.patches import FancyBboxPatch, Circle, Wedge
from matplotlib.lines import Line2D
import numpy as np
import os

os.makedirs('/home/claude/charts', exist_ok=True)

# ── Palette ──────────────────────────────────────────────────────
C = {
    'blue':    '#1B98E0',
    'orange':  '#FF6B35',
    'teal':    '#00C49A',
    'pink':    '#FF3D71',
    'amber':   '#FFAA00',
    'purple':  '#7C5CBF',
    'green':   '#2ECC71',
    'red':     '#E74C3C',
    'bg':      '#FFFFFF',
    'panel':   '#F4F7FC',
    'text':    '#0D1B2A',
    'muted':   '#6B7A8D',
    'grid':    '#E2E8F0',
}

STRAT_COLORS = [C['blue'], C['orange'], C['teal'], C['pink'], C['amber'], C['purple'], C['green'], C['red']]

plt.rcParams.update({
    'font.family':        'DejaVu Sans',
    'figure.facecolor':   C['bg'],
    'axes.facecolor':     C['panel'],
    'axes.edgecolor':     C['grid'],
    'axes.labelcolor':    C['text'],
    'axes.titleweight':   'bold',
    'axes.titlesize':     13,
    'text.color':         C['text'],
    'xtick.color':        C['muted'],
    'ytick.color':        C['muted'],
    'grid.color':         C['grid'],
    'grid.linestyle':     '--',
    'grid.alpha':         0.8,
    'axes.spines.top':    False,
    'axes.spines.right':  False,
})

# ══════════════════════════════════════════════════════════════════
# CHART 1 — Strategy Frequency Horizontal Bar
# "Micro-Irrigation & Farm Ponds Dominate India's Water Playbook"
# ══════════════════════════════════════════════════════════════════
strategies = [
    ('Micro-Irrigation\n(Drip / Sprinkler)', 6),
    ('Farm Pond &\nRainwater Harvesting', 5),
    ('Watershed &\nLand Treatment', 3),
    ('Traditional System\nRevival', 3),
    ('Springshed\nRejuvenation', 2),
    ('In-Situ Moisture\nConservation', 2),
    ('Ecological\nRestoration', 1),
    ('Protected\nCultivation', 1),
]
strategies.sort(key=lambda x: x[1])
labels, counts = zip(*strategies)
colors_bar = [STRAT_COLORS[i % len(STRAT_COLORS)] for i in range(len(labels))]

fig, ax = plt.subplots(figsize=(11, 6.5))
fig.patch.set_facecolor(C['bg'])
bars = ax.barh(labels, counts, color=colors_bar, height=0.62, zorder=3)
ax.set_axisbelow(True)
ax.xaxis.grid(True, zorder=0)
ax.set_xlabel('Number of Case Studies', fontsize=11, labelpad=8)
ax.set_xlim(0, 8.5)

# Value labels
for bar, val in zip(bars, counts):
    ax.text(val + 0.15, bar.get_y() + bar.get_height()/2,
            f'{val}', va='center', fontsize=12, fontweight='bold', color=C['text'])

# Annotation
ax.annotate('6 of 21 cases\nuse micro-irrigation',
            xy=(6, 7), xytext=(6.5, 5.8),
            arrowprops=dict(arrowstyle='->', color=C['blue'], lw=1.8),
            fontsize=9.5, color=C['blue'], fontweight='bold')

ax.set_title('Micro-Irrigation & Farm Ponds Dominate India\'s Water Success Playbook',
             pad=14, fontsize=13, color=C['text'])
ax.tick_params(axis='y', labelsize=9.5)

# Subtle right-side annotation
ax.text(8.3, -0.8, 'n=21 cases', fontsize=8, color=C['muted'], ha='right')
plt.tight_layout()
plt.savefig('/home/claude/charts/chart1_strategy_freq.png', dpi=150, bbox_inches='tight',
            facecolor=C['bg'])
plt.close()
print("Chart 1 done")

# ══════════════════════════════════════════════════════════════════
# CHART 2 — Quantitative Outcomes Lollipop
# "The Numbers Don't Lie: 40–87% Gains Achieved Across Strategies"
# ══════════════════════════════════════════════════════════════════
outcomes = [
    ('HP Watershed\n(+Agri Land)', '+87%', 87, 'Watershed', C['teal']),
    ('Tulshamma Drip\n(Sugarcane Yield)', '+80%', 80, 'Micro-Irrigation', C['blue']),
    ('Gujarat Drip\n(Water Saved)', '+49%', 49, 'Micro-Irrigation', C['blue']),
    ('Meghalaya Spring\n(Discharge)', '+40%', 40, 'Springshed', C['purple']),
    ('Gujarat Solar\n(Power Saved)', '+40%', 40, 'Micro-Irrigation', C['blue']),
    ('Gabion Structures\n(Crop Yield)', '+50%', 50, 'Watershed', C['teal']),
    ('Farm Pond Assam\n(Crop Yield)', '+35%', 35, 'Farm Pond', C['orange']),
    ('Malabhai Pond\n(Crop Yield)', '+27.5%', 27.5, 'Farm Pond', C['orange']),
    ('Rameshwar Dayal\n(Millet Yield)', '+27.5%', 27.5, 'In-Situ', C['green']),
    ('Padma BMP\n(Ragi Yield)', '+17.5%', 17.5, 'In-Situ', C['green']),
]
outcomes.sort(key=lambda x: x[2], reverse=True)

fig, ax = plt.subplots(figsize=(11, 6.5))
fig.patch.set_facecolor(C['bg'])
ax.set_facecolor(C['panel'])

ys = range(len(outcomes))
for i, (label, pct_str, val, strat, col) in enumerate(outcomes):
    # horizontal line
    ax.plot([0, val], [i, i], color=col, linewidth=2.5, alpha=0.7, zorder=2)
    # circle
    ax.scatter([val], [i], color=col, s=260, zorder=5, edgecolors='white', linewidths=1.8)
    ax.text(val + 1.5, i, pct_str, va='center', fontsize=10.5,
            fontweight='bold', color=col)

ax.set_yticks(list(ys))
ax.set_yticklabels([o[0] for o in outcomes], fontsize=9)
ax.set_xlabel('Percentage Improvement (%)', fontsize=11, labelpad=8)
ax.set_xlim(-3, 105)
ax.xaxis.grid(True, zorder=0)
ax.set_axisbelow(True)

# Legend
legend_items = [
    mpatches.Patch(color=C['blue'], label='Micro-Irrigation'),
    mpatches.Patch(color=C['teal'], label='Watershed'),
    mpatches.Patch(color=C['orange'], label='Farm Pond'),
    mpatches.Patch(color=C['green'], label='In-Situ Conservation'),
    mpatches.Patch(color=C['purple'], label='Springshed'),
]
ax.legend(handles=legend_items, loc='lower right', fontsize=8.5,
          framealpha=0.9, edgecolor=C['grid'])

ax.set_title('The Numbers Don\'t Lie: 40–87% Gains Achieved Across Water Strategies',
             pad=14, fontsize=13)
plt.tight_layout()
plt.savefig('/home/claude/charts/chart2_outcomes_lollipop.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 2 done")

# ══════════════════════════════════════════════════════════════════
# CHART 3 — CG Applicability by Strategy (Grouped Stacked Bar)
# "13 of 21 Cases Score Very High or High for Chhattisgarh"
# ══════════════════════════════════════════════════════════════════
strat_labels = [
    'Micro-\nIrrigation',
    'Farm Pond /\nHarvesting',
    'Watershed\nMgmt',
    'Traditional\nRevival',
    'Springshed',
    'In-Situ\nConserv.',
    'Others',
]
very_high = [3, 3, 1, 2, 0, 1, 2]
high      = [2, 2, 2, 1, 0, 1, 0]
medium    = [0, 0, 0, 0, 2, 0, 1]
low       = [0, 0, 0, 0, 0, 0, 1]

x = np.arange(len(strat_labels))
w = 0.55

fig, ax = plt.subplots(figsize=(11, 6.5))
fig.patch.set_facecolor(C['bg'])
ax.set_facecolor(C['panel'])

b1 = ax.bar(x, very_high, width=w, label='Very High', color=C['green'],   zorder=3)
b2 = ax.bar(x, high,  width=w, bottom=very_high, label='High', color=C['blue'], zorder=3)
med_bottom = [a+b for a,b in zip(very_high, high)]
b3 = ax.bar(x, medium, width=w, bottom=med_bottom, label='Medium', color=C['amber'], zorder=3)
low_bottom = [a+b for a,b in zip(med_bottom, medium)]
b4 = ax.bar(x, low, width=w, bottom=low_bottom, label='Low / Med', color=C['red'], zorder=3)

ax.set_xticks(x)
ax.set_xticklabels(strat_labels, fontsize=9.5)
ax.yaxis.grid(True, zorder=0)
ax.set_axisbelow(True)
ax.set_ylabel('Number of Cases', fontsize=11)
ax.set_ylim(0, 7.5)

# Total labels on top
totals = [sum(v) for v in zip(very_high, high, medium, low)]
for i, tot in enumerate(totals):
    ax.text(i, tot + 0.12, str(tot), ha='center', fontsize=11,
            fontweight='bold', color=C['text'])

# Annotation
ax.annotate('All 6 micro-irrigation\ncases: High or Very High!',
            xy=(0, 5.3), xytext=(0.9, 6.8),
            arrowprops=dict(arrowstyle='->', color=C['green'], lw=1.8),
            fontsize=9, color=C['green'], fontweight='bold')

ax.legend(fontsize=9, loc='upper right', framealpha=0.9)
ax.set_title('Every Micro-Irrigation & Farm Pond Case Rates High for Chhattisgarh Applicability',
             pad=14, fontsize=13)
plt.tight_layout()
plt.savefig('/home/claude/charts/chart3_cg_applicability.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 3 done")

# ══════════════════════════════════════════════════════════════════
# CHART 4 — Climate Challenge Donut
# "Drought & Water Scarcity Define 57% of Case Contexts"
# ══════════════════════════════════════════════════════════════════
climate_labels = [
    'Drought-Prone\n/ Rainfed',
    'Water Scarce\n/ Declining Table',
    'Hilly / Semi-Arid',
    'Saline / Arid /\nExtreme',
    'Plains /\nFertile',
]
climate_vals = [8, 4, 5, 2, 2]
climate_cols = [C['orange'], C['red'], C['teal'], C['purple'], C['green']]
explode = [0.05, 0.05, 0.02, 0.02, 0.02]

fig, ax = plt.subplots(figsize=(8.5, 7))
fig.patch.set_facecolor(C['bg'])
wedges, texts, autotexts = ax.pie(
    climate_vals, labels=None, colors=climate_cols,
    explode=explode, autopct='%1.0f%%', startangle=130,
    pctdistance=0.72,
    wedgeprops=dict(width=0.55, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=11, fontweight='bold', color='white'),
)
for a in autotexts:
    a.set_fontsize(10)
    a.set_fontweight('bold')
    a.set_color('white')
    a.set_path_effects([pe.withStroke(linewidth=2, foreground='black')])

# Centre text
ax.text(0, 0.08, '21', ha='center', va='center', fontsize=30,
        fontweight='bold', color=C['text'])
ax.text(0, -0.22, 'Case Studies', ha='center', va='center', fontsize=10,
        color=C['muted'])

# Legend
patches = [mpatches.Patch(color=c, label=l) for c, l in zip(climate_cols, climate_labels)]
ax.legend(handles=patches, loc='lower center', bbox_to_anchor=(0.5, -0.12),
          ncol=3, fontsize=9, framealpha=0.9, edgecolor=C['grid'])

ax.set_title('Water Scarcity & Drought Define 57% of All Case Contexts',
             pad=16, fontsize=13, color=C['text'])
plt.tight_layout()
plt.savefig('/home/claude/charts/chart4_climate_donut.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 4 done")

# ══════════════════════════════════════════════════════════════════
# CHART 5 — Geographic Bubble Map (India approximate)
# "Success Spans 14 States — From Ladakh's Trenches to CG's Drip"
# ══════════════════════════════════════════════════════════════════
state_data = [
    ('Andhra Pradesh',     15.9,  79.7,  'Very High', 1, C['green']),
    ('Chhattisgarh',       21.3,  81.9,  'Very High', 1, C['green']),
    ('Punjab',             31.1,  75.3,  'High',      1, C['blue']),
    ('Arunachal Pradesh',  28.2,  94.7,  'Medium',    1, C['amber']),
    ('Bihar',              25.1,  85.3,  'High',      1, C['blue']),
    ('Gujarat',            22.3,  71.2,  'Very High', 4, C['green']),
    ('Himachal Pradesh',   31.1,  77.2,  'High',      1, C['blue']),
    ('Karnataka',          15.3,  75.7,  'Very High', 5, C['green']),
    ('Meghalaya',          25.5,  91.4,  'Medium',    1, C['amber']),
    ('Assam',              26.2,  92.9,  'High',      1, C['blue']),
    ('Haryana',            29.1,  76.1,  'High',      1, C['blue']),
    ('Ladakh',             34.2,  77.6,  'Medium',    1, C['amber']),
    ('Madhya Pradesh',     22.9,  78.7,  'Very High', 2, C['green']),
    ('Bundelkhand (UP)',   25.5,  79.5,  'Very High', 1, C['green']),
]

fig, ax = plt.subplots(figsize=(10, 10))
fig.patch.set_facecolor(C['bg'])
ax.set_facecolor('#E8F4FD')
ax.set_xlim(67, 98)
ax.set_ylim(6, 38)

# India boundary approximation (simplified polygon)
india_lon = [68.1, 72.6, 74.8, 68.4, 68.1, 69.5, 70.1, 72.0, 76.5, 80.0,
             81.0, 83.5, 85.0, 87.0, 88.5, 90.0, 91.5, 93.0, 95.5, 97.5,
             97.3, 95.2, 93.1, 91.5, 89.5, 88.0, 86.5, 85.0, 80.5, 77.5,
             76.5, 75.0, 73.5, 72.5, 70.5, 68.1]
india_lat = [23.0, 23.8, 24.5, 27.3, 28.5, 30.0, 32.0, 34.5, 35.5, 36.5,
             36.5, 35.5, 34.0, 32.5, 30.5, 28.5, 27.0, 26.0, 27.5, 29.5,
             27.5, 25.5, 22.0, 20.5, 22.0, 21.5, 20.0, 17.5, 14.5, 12.5,
             11.0,  9.5,  8.5,  8.5, 20.0, 23.0]
ax.fill(india_lon, india_lat, color='#D4E9C8', alpha=0.5, zorder=1)
ax.plot(india_lon, india_lat, color='#8AAB78', linewidth=1.5, zorder=2)

# Highlight CG
cg_lon = [80.2, 83.2, 84.1, 83.5, 80.5, 80.2]
cg_lat = [17.8, 17.8, 19.0, 22.0, 22.0, 17.8]
ax.fill(cg_lon, cg_lat, color=C['orange'], alpha=0.3, zorder=2)
ax.plot(cg_lon, cg_lat, color=C['orange'], linewidth=2, zorder=3)
ax.text(81.8, 19.8, 'CG', fontsize=9, color=C['orange'],
        fontweight='bold', ha='center')

for name, lat, lon, applic, count, col in state_data:
    size = 120 + count * 180
    ax.scatter(lon, lat, s=size, color=col, alpha=0.85, zorder=5,
               edgecolors='white', linewidths=1.5)
    ax.text(lon, lat, str(count), ha='center', va='center',
            fontsize=8.5, fontweight='bold', color='white', zorder=6)
    # label offset
    offset_lon = 0.4 if lon < 85 else -3
    offset_lat = 0.6
    ax.text(lon + offset_lon, lat + offset_lat, name.split('(')[0].strip(),
            fontsize=7, color=C['text'], ha='center', zorder=6,
            bbox=dict(boxstyle='round,pad=0.1', fc='white', alpha=0.6, ec='none'))

# Legend
legend_items = [
    mpatches.Patch(color=C['green'], label='Very High CG Applicability'),
    mpatches.Patch(color=C['blue'],  label='High CG Applicability'),
    mpatches.Patch(color=C['amber'], label='Medium CG Applicability'),
    mpatches.Patch(color=C['orange'], label='Chhattisgarh (our region)'),
]
ax.legend(handles=legend_items, loc='lower left', fontsize=8.5,
          framealpha=0.95, edgecolor=C['grid'])

ax.text(0.98, 0.02, 'Bubble size = no. of\ncase studies in state',
        transform=ax.transAxes, fontsize=7.5, ha='right',
        color=C['muted'], style='italic')

ax.set_title('Success Spans 14 States — From Ladakh\'s Trenches to Karnataka\'s Orchards',
             pad=14, fontsize=13)
ax.set_xlabel('Longitude', fontsize=9, color=C['muted'])
ax.set_ylabel('Latitude', fontsize=9, color=C['muted'])
ax.tick_params(labelsize=8)
plt.tight_layout()
plt.savefig('/home/claude/charts/chart5_geo_bubble.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 5 done")

# ══════════════════════════════════════════════════════════════════
# CHART 6 — Cost vs Impact Scatter (Low-cost vs High-tech quadrant)
# "Low-Cost Methods Match or Beat High-Tech Solutions"
# ══════════════════════════════════════════════════════════════════
cases_scatter = [
    ('Ahar-Pyne Revival\n(Bihar)', 1, 4, 'Traditional', C['amber']),
    ('Tank Silt\n(Karnataka)', 1, 3.5, 'Traditional', C['amber']),
    ('Havelis Revival\n(Bundelkhand)', 1.5, 4, 'Traditional', C['amber']),
    ('Springshed Recharge\n(Meghalaya)', 2, 3.5, 'Community', C['teal']),
    ('Farm Pond\n(Assam)', 2, 4, 'Farm Pond', C['orange']),
    ('Farm Pond\n(Gujarat)', 2, 4.5, 'Farm Pond', C['orange']),
    ('Gabion Structures\n(MP)', 2.5, 4.5, 'Low-Cost Infra', C['green']),
    ('Watershed Mgmt\n(HP)', 3, 5, 'Watershed', C['purple']),
    ('In-Situ Conservation\n(Haryana)', 1.5, 3.5, 'In-Situ', C['green']),
    ('Drip + Fertigation\n(Gujarat)', 4, 5, 'High-Tech', C['blue']),
    ('Drip + Solar\n(Gujarat)', 4.5, 4.5, 'High-Tech', C['blue']),
    ('Automated Drip\n(CG)', 4, 4, 'High-Tech', C['blue']),
    ('Check Dam + Solar\n(Gujarat)', 3.5, 4.5, 'Community Infra', C['teal']),
    ('Mangrove Restoration\n(Kutch)', 2, 3, 'Ecological', C['red']),
    ('Trench Cultivation\n(Ladakh)', 2.5, 3.5, 'Low-Cost Infra', C['green']),
    ('Barren Reclamation\n(Karnataka)', 2, 5, 'Farm Pond', C['orange']),
]

fig, ax = plt.subplots(figsize=(11, 8))
fig.patch.set_facecolor(C['bg'])
ax.set_facecolor(C['panel'])

for name, cost, impact, cat, col in cases_scatter:
    ax.scatter(cost, impact, s=200, color=col, zorder=5,
               edgecolors='white', linewidths=1.5, alpha=0.9)

# Axis labels
ax.set_xlabel('Implementation Cost  (1 = Minimal, 5 = Capital-Intensive)', fontsize=10.5, labelpad=10)
ax.set_ylabel('Impact Score  (1 = Low, 5 = High)', fontsize=10.5, labelpad=10)
ax.set_xlim(0, 6)
ax.set_ylim(1.5, 6)

# Quadrant shading
ax.axvline(x=2.75, color=C['muted'], linewidth=1.2, linestyle='--', alpha=0.5)
ax.axhline(y=3.75, color=C['muted'], linewidth=1.2, linestyle='--', alpha=0.5)

ax.text(1.3, 5.7, 'LOW COST\nHIGH IMPACT\n★ SWEET SPOT', fontsize=9,
        color=C['green'], fontweight='bold', ha='center',
        bbox=dict(boxstyle='round,pad=0.4', fc='#E8FFF3', ec=C['green'], alpha=0.8))
ax.text(4.2, 5.7, 'HIGH COST\nHIGH IMPACT', fontsize=9,
        color=C['blue'], fontweight='bold', ha='center',
        bbox=dict(boxstyle='round,pad=0.4', fc='#E8F4FF', ec=C['blue'], alpha=0.8))
ax.text(1.3, 2.0, 'LOW COST\nLOW IMPACT', fontsize=9,
        color=C['muted'], fontweight='bold', ha='center')
ax.text(4.2, 2.0, 'HIGH COST\nLOW IMPACT', fontsize=9,
        color=C['red'], fontweight='bold', ha='center',
        bbox=dict(boxstyle='round,pad=0.4', fc='#FFE8E8', ec=C['red'], alpha=0.8))

# Annotate a few key ones
highlights = [
    (2, 5, 'Barren Reclamation\n→ Rs 45L Turnover', C['orange'], (3.2, 5.4)),
    (4, 5, 'Drip+Fertigation\n→ +80% Yield', C['blue'], (4.9, 5.6)),
    (2.5, 4.5, 'Gabion Structures\n→ +50% Yield', C['green'], (0.8, 4.7)),
]
for x0, y0, txt, col, (xt, yt) in highlights:
    ax.annotate(txt, xy=(x0, y0), xytext=(xt, yt),
                arrowprops=dict(arrowstyle='->', color=col, lw=1.5),
                fontsize=8, color=col, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.2', fc='white', alpha=0.7, ec='none'))

# Legend
unique_cats = {}
for _, _, _, cat, col in cases_scatter:
    unique_cats[cat] = col
leg_handles = [mpatches.Patch(color=v, label=k) for k,v in unique_cats.items()]
ax.legend(handles=leg_handles, fontsize=8.5, loc='lower right',
          framealpha=0.9, edgecolor=C['grid'], ncol=2)

ax.xaxis.grid(True, zorder=0); ax.yaxis.grid(True, zorder=0)
ax.set_axisbelow(True)
ax.set_title('Low-Cost Traditional & Community Methods Match High-Tech in Impact',
             pad=14, fontsize=13)
plt.tight_layout()
plt.savefig('/home/claude/charts/chart6_cost_impact.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 6 done")

# ══════════════════════════════════════════════════════════════════
# CHART 7 — Before/After Comparison Bar (Key outcomes)
# "Water-First Transforms Farms: Before vs After Snapshots"
# ══════════════════════════════════════════════════════════════════
ba_cases = [
    ('Gujarat Drip\n(Water Use)',     100, 51,  '49% saved',  C['blue']),
    ('Tulshamma\n(Sugarcane t/ha)',   25,  45,  '+80%',       C['orange']),
    ('HP Watershed\n(Agri Land idx)', 100, 187, '+87%',       C['teal']),
    ('Gabion Nallah\n(Well Level m)', 100, 200, '+2m rise',   C['purple']),
    ('Malabhai Pond\n(Yield idx)',    100, 128, '+28%',       C['green']),
]

fig, axes = plt.subplots(1, len(ba_cases), figsize=(13, 6.5), sharey=False)
fig.patch.set_facecolor(C['bg'])

for i, (ax, (case, before, after, label, col)) in enumerate(zip(axes, ba_cases)):
    ax.set_facecolor(C['panel'])
    bars = ax.bar(['Before', 'After'], [before, after],
                  color=['#CBD5E0', col], width=0.55, zorder=3,
                  edgecolor='white', linewidth=1.5)
    ax.set_title(case, fontsize=8.5, fontweight='bold', pad=6)
    ax.set_ylim(0, max(after, before) * 1.35)
    ax.yaxis.grid(True, zorder=0); ax.set_axisbelow(True)
    ax.tick_params(axis='x', labelsize=9)
    ax.tick_params(axis='y', labelsize=7.5)
    # Change label
    ax.text(0.5, max(after, before) * 1.18, label,
            ha='center', fontsize=10.5, fontweight='bold', color=col,
            transform=ax.transAxes)
    # Value labels on bars
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + max(before,after)*0.02,
                f'{h:.0f}', ha='center', fontsize=9, fontweight='bold', color=C['text'])
    # Arrow
    ax.annotate('', xy=(1, after), xytext=(0, before),
                xycoords=('data', 'data'), textcoords=('data', 'data'),
                arrowprops=dict(arrowstyle='->', color=col, lw=2))

fig.suptitle('Water-First Transforms Farms: Before vs. After Snapshots Across 5 Key Cases',
             fontsize=12.5, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/home/claude/charts/chart7_before_after.png', dpi=150,
            bbox_inches='tight', facecolor=C['bg'])
plt.close()
print("Chart 7 done")

print("\nAll charts saved to /home/claude/charts/")
