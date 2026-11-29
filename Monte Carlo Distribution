import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Reproducibility
np.random.seed(42)
N = 10_000

# Base TTM Inputs (Nov 2026, $ Billions)
# Amer Sports (AS): Rev = $7.85B, EV = $18.43B
# Deckers Outdoor (DECK): Rev = $5.58B, EV = $10.75B

def run_monte_carlo(rev0, ev0, g_tri, fcf_tri, mult_tri, n=10_000):
    """Runs N-iteration 3-year EV return simulation using triangular distributions."""
    g = np.random.triangular(g_tri[0], g_tri[1], g_tri[2], n)
    fcf_m = np.random.triangular(fcf_tri[0], fcf_tri[1], fcf_tri[2], n)
    mult = np.random.triangular(mult_tri[0], mult_tri[1], mult_tri[2], n)

    rev3 = rev0 * ((1 + g) ** 3)
    fcf3 = rev3 * fcf_m
    exit_ev = fcf3 * mult
    ret_pct = (exit_ev / ev0 - 1) * 100
    return ret_pct, exit_ev

# Triangular assumptions: (min, base/mode, max)
as_ret, _ = run_monte_carlo(7.85, 18.43, (0.08, 0.18, 0.26), (0.09, 0.13, 0.16), (13, 18, 23), N)
deck_ret, _ = run_monte_carlo(5.58, 10.75, (-0.02, 0.06, 0.14), (0.13, 0.17, 0.20), (9, 13, 17), N)

for name, r in [("Amer Sports (AS)", as_ret), ("Deckers Outdoor (DECK)", deck_ret)]:
    print(f"=== {name} (N={N:,}) ===")
    print(f"Mean Return: {np.mean(r):+.1f}% | Median: {np.median(r):+.1f}% | Std Dev: {np.std(r):.1f}%")
    print(f"10th Pct: {np.percentile(r, 10):+.1f}% | 90th Pct: {np.percentile(r, 90):+.1f}%")
    print(f"Prob of Loss (<0%): {np.mean(r < 0)*100:.1f}% | Prob of >30%: {np.mean(r > 30)*100:.1f}%\n")

# Chart 1: Monte Carlo Distribution
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)
sns.kdeplot(as_ret, fill=True, alpha=0.35, color='#1f77b4', linewidth=2.2,
            label=f'Amer Sports (AS) | Median: {np.median(as_ret):+.1f}% | P(Loss): {np.mean(as_ret<0)*100:.1f}%', ax=ax)
sns.kdeplot(deck_ret, fill=True, alpha=0.35, color='#2ca02c', linewidth=2.2,
            label=f'Deckers (DECK) | Median: {np.median(deck_ret):+.1f}% | P(Loss): {np.mean(deck_ret<0)*100:.1f}%', ax=ax)
ax.axvline(0, color='#d62728', linestyle='--', linewidth=1.5, label='Breakeven (0%)')
ax.set_title('3-Year Enterprise Value Return Distribution (10,000 Monte Carlo Simulations)', fontsize=13, fontweight='bold')
ax.set_xlabel('Projected 3-Year Enterprise Value Return (%)', fontsize=11, fontweight='bold')
ax.set_ylabel('Probability Density', fontsize=11, fontweight='bold')
ax.set_xlim(-60, 200)
ax.legend(frameon=True, facecolor='white', fontsize=9.5)
plt.tight_layout()
plt.savefig('charts/monte_carlo_dist.png', dpi=150)

# Chart 2: 2D Sensitivity Heatmaps
fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=150)

deck_g, deck_m = [0.00, 0.03, 0.06, 0.09, 0.12], [0.14, 0.155, 0.17, 0.185, 0.20]
deck_grid = np.array([[(5.58 * ((1 + g)**3) * m * 13 / 10.75 - 1) * 100 for g in deck_g] for m in deck_m])
sns.heatmap(deck_grid, annot=True, fmt="+.0f", cmap="RdYlGn", center=0,
            xticklabels=[f"{x*100:.0f}%" for x in deck_g], yticklabels=[f"{y*100:.1f}%" for y in deck_m],
            cbar_kws={'label': '3Y EV Return (%)'}, ax=axes[0])
axes[0].set_title('Deckers (DECK) — 3Y EV Return (%)\n(Fixed Exit EV/FCF = 13x)', fontweight='bold')
axes[0].set_xlabel('Annual Revenue Growth (CAGR)', fontweight='bold')
axes[0].set_ylabel('Year 3 FCF Margin', fontweight='bold')

as_g, as_m = [0.10, 0.14, 0.18, 0.22, 0.26], [0.10, 0.115, 0.13, 0.145, 0.16]
as_grid = np.array([[(7.85 * ((1 + g)**3) * m * 18 / 18.43 - 1) * 100 for g in as_g] for m in as_m])
sns.heatmap(as_grid, annot=True, fmt="+.0f", cmap="RdYlGn", center=0,
            xticklabels=[f"{x*100:.0f}%" for x in as_g], yticklabels=[f"{y*100:.1f}%" for y in as_m],
            cbar_kws={'label': '3Y EV Return (%)'}, ax=axes[1])
axes[1].set_title('Amer Sports (AS) — 3Y EV Return (%)\n(Fixed Exit EV/FCF = 18x)', fontweight='bold')
axes[1].set_xlabel('Annual Revenue Growth (CAGR)', fontweight='bold')
axes[1].set_ylabel('Year 3 FCF Margin', fontweight='bold')

plt.tight_layout()
plt.savefig('charts/sensitivity_heatmap.png', dpi=150)
