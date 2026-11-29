import numpy as np
import matplotlib.pyplot as plt

# Official Full-Year Filings Data
# Amer Sports FY2025 (Ended Dec 31, 2025) - Total: $6,566M
as_segments = ["Technical Apparel\n(Arc'teryx)", "Outdoor Performance\n(Salomon)", "Ball & Racquet\n(Wilson)"]
as_rev = [2.856, 2.404, 1.307]
as_share = [43.5, 36.6, 19.9]
as_margin = [21.6, 12.5, 3.6]

# Deckers Outdoor FY2023 - FY2026 (Ended Mar 31, 2026) - $ Billions
deck_years = ['FY23\n($3.63B)', 'FY24\n($4.29B)', 'FY25\n($4.99B)', 'FY26\n($5.47B)']
ugg_rev = np.array([1.929, 2.239, 2.531, 2.739])
hoka_rev = np.array([1.413, 1.807, 2.233, 2.587])
other_rev = np.array([0.285, 0.242, 0.221, 0.146])
total_deck = ugg_rev + hoka_rev + other_rev
hoka_pct = (hoka_rev / total_deck) * 100
ugg_pct = (ugg_rev / total_deck) * 100

plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.5), dpi=150)

# Panel 1: Amer Sports Segment Revenue vs. Operating Margin
x = np.arange(len(as_segments))
ax1.bar(x, as_rev, width=0.52, color=['#1f77b4', '#4fa3d1', '#a6bddb'],
        edgecolor='#0d3b66', linewidth=1.1, label='FY25 Segment Revenue ($B)')
ax1_twin = ax1.twinx()
ax1_twin.plot(x, as_margin, color='#d62728', marker='D', markersize=9, linewidth=2.6,
              label='FY25 Adj. Operating Margin (%)')

for i, (rev, sh, m) in enumerate(zip(as_rev, as_share, as_margin)):
    ax1.annotate(f'${rev:.2f}B\n({sh:.1f}%)', xy=(i, rev), xytext=(0, 7), textcoords='offset points',
                 ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0d3b66')
    offset_y = -22 if i in (0, 1) else 14
    ax1_twin.annotate(f'{m:.1f}% EBIT', xy=(i, m), xytext=(0, offset_y), textcoords='offset points',
                      ha='center', fontsize=9.5, fontweight='bold', color='#b22222',
                      bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#d62728', alpha=0.95))

ax1.set_title('Amer Sports (AS) — Segment Revenue & Margin Drag (FY25)\n(Wilson at 3.6% Margin Pulls Down Consolidated EBIT)', fontsize=11.2, fontweight='bold', pad=12)
ax1.set_ylabel('Segment Revenue ($ Billions)', fontsize=10.5, fontweight='bold', color='#0d3b66')
ax1_twin.set_ylabel('Adjusted Operating Margin (%)', fontsize=10.5, fontweight='bold', color='#b22222')
ax1.set_xticks(x)
ax1.set_xticklabels(as_segments, fontsize=9.5, fontweight='bold')
ax1.set_ylim(0, 3.65)
ax1_twin.set_ylim(0, 30)
ax1_twin.grid(False)
l1, lb1 = ax1.get_legend_handles_labels()
l2, lb2 = ax1_twin.get_legend_handles_labels()
ax1.legend(l1 + l2, lb1 + lb2, frameon=True, facecolor='white', fontsize=9, loc='upper right')

# Panel 2: Deckers Outdoor Brand Mix Shift (FY23 - FY26)
x2 = np.arange(len(deck_years))
ax2.bar(x2, ugg_rev, width=0.52, label='UGG (Cash Cow)', color='#d9822b', edgecolor='#6e3f0f', linewidth=0.9)
ax2.bar(x2, hoka_rev, width=0.52, bottom=ugg_rev, label='HOKA (Growth Engine)', color='#2ca02c', edgecolor='#145214', linewidth=0.9)
ax2.bar(x2, other_rev, width=0.52, bottom=ugg_rev + hoka_rev, label='Other Brands (Phasing Out)', color='#bdbdbd', edgecolor='#636363', linewidth=0.9)

for i in range(len(deck_years)):
    ax2.text(i, ugg_rev[i] / 2, f'${ugg_rev[i]:.2f}B\n({ugg_pct[i]:.1f}%)', ha='center', va='center', fontsize=9, fontweight='bold', color='white')
    ax2.text(i, ugg_rev[i] + hoka_rev[i] / 2, f'${hoka_rev[i]:.2f}B\n({hoka_pct[i]:.1f}%)', ha='center', va='center', fontsize=9, fontweight='bold', color='white')

ax2.set_title('Deckers Outdoor (DECK) — Brand Mix Shift (FY23–FY26)\n(HOKA + UGG Now Drive 97.3% of Total Revenue)', fontsize=11.2, fontweight='bold', pad=12)
ax2.set_ylabel('Annual Net Sales ($ Billions)', fontsize=10.5, fontweight='bold')
ax2.set_xticks(x2)
ax2.set_xticklabels(deck_years, fontsize=9.8, fontweight='bold')
ax2.set_ylim(0, 6.4)
ax2.legend(frameon=True, facecolor='white', fontsize=9, loc='upper left')

plt.tight_layout()
plt.savefig('segment_breakdown.png', dpi=150)
