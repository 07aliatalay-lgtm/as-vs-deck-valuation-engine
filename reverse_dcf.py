import numpy as np
from scipy.optimize import brentq
import matplotlib.pyplot as plt

# TTM Enterprise Value & Free Cash Flow (Nov 2026, $ Billions)
as_ev, as_fcf = 18.43, 0.859
deck_ev, deck_fcf = 10.75, 1.053

def dcf_ev(fcf0, g, wacc=0.10, years=5, g_term=0.03):
    """5-year explicit FCF projection + Gordon Growth Terminal Value."""
    pv = 0.0
    fcf = fcf0
    for t in range(1, years + 1):
        fcf *= (1 + g)
        pv += fcf / ((1 + wacc) ** t)
    tv = fcf * (1 + g_term) / (wacc - g_term)
    return pv + tv / ((1 + wacc) ** years)

def implied_growth(ev_target, fcf0, wacc=0.10, years=5, g_term=0.03):
    """Solves for the 5-year FCF CAGR implied by today's Enterprise Value."""
    return brentq(lambda g: dcf_ev(fcf0, g, wacc, years, g_term) - ev_target, -0.50, 1.00) * 100

waccs = [0.09, 0.10, 0.11]
as_vals = [implied_growth(as_ev, as_fcf, w) for w in waccs]
deck_vals = [implied_growth(deck_ev, deck_fcf, w) for w in waccs]

for w, a, d in zip(waccs, as_vals, deck_vals):
    print(f"WACC {w*100:.0f}% -> AS Implied 5Y FCF CAGR: {a:+.1f}% | DECK Implied 5Y FCF CAGR: {d:+.1f}%")

# Plot Reverse DCF comparison
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=150)
x, width = np.arange(len(waccs)), 0.34

bars_as = ax.bar(x - width/2, as_vals, width, label='Amer Sports (AS) — 21.5x EV/FCF', color='#1f77b4', edgecolor='black', linewidth=0.7)
bars_deck = ax.bar(x + width/2, deck_vals, width, label='Deckers Outdoor (DECK) — 10.2x EV/FCF', color='#2ca02c', edgecolor='black', linewidth=0.7)
ax.axhline(0, color='#d62728', linewidth=1.4, linestyle='--')

for bar in bars_as:
    h = bar.get_height()
    ax.annotate(f'{h:+.1f}%', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 5),
                textcoords="offset points", ha='center', va='bottom', fontsize=10.5, fontweight='bold', color='#1f77b4')

for bar in bars_deck:
    h = bar.get_height()
    ax.annotate(f'{h:+.1f}%', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, -15),
                textcoords="offset points", ha='center', va='top', fontsize=10.5, fontweight='bold', color='#1e7e1e')

ax.set_title('Reverse DCF: Market-Implied 5-Year Annual FCF Growth Rate\n(Terminal Growth = 3.0% | Across 9%–11% Discount Rates)', fontsize=12.5, fontweight='bold', pad=14)
ax.set_ylabel('Implied 5-Year FCF CAGR (%)', fontsize=11, fontweight='bold')
ax.set_xlabel('Discount Rate (WACC)', fontsize=11, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(['9.0% WACC\n(Low Risk)', '10.0% WACC\n(Base Hurdle)', '11.0% WACC\n(High Risk)'], fontsize=10, fontweight='bold')
ax.set_ylim(-13, 21)
ax.legend(frameon=True, facecolor='white', fontsize=10, loc='upper left')
plt.tight_layout()
plt.savefig('charts/reverse_dcf.png', dpi=150)
