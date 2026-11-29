import numpy as np
import matplotlib.pyplot as plt

def simulate_per_share(name, rev0, mcap0, net_debt0, g, fcf_margins, exit_mult,
                       buyback_pct_fcf=0.0, annual_dilution=0.0, start_shares=100.0):
    """Simulates 3-year Enterprise Value vs. Per-Share Equity Return with buybacks/dilution."""
    ev0 = mcap0 + net_debt0
    price0 = mcap0 / start_shares
    rev, net_debt, shares = rev0, net_debt0, start_shares

    start_mult = ev0 / (rev0 * (0.1888 if 'DECK' in name else 0.1094))
    mults = np.linspace(start_mult, exit_mult, len(fcf_margins) + 1)[1:]

    for m, mult_t in zip(fcf_margins, mults):
        rev *= (1 + g)
        fcf_t = rev * m
        bb_cash = fcf_t * buyback_pct_fcf
        net_debt -= (fcf_t - bb_cash)

        ev_t = fcf_t * mult_t
        price_t = (ev_t - net_debt) / shares
        shares = shares * (1 + annual_dilution)
        if bb_cash > 0:
            shares -= bb_cash / price_t

    exit_ev = fcf_t * exit_mult
    exit_price = (exit_ev - net_debt) / shares
    ev_ret = (exit_ev / ev0 - 1) * 100
    ps_ret = (exit_price / price0 - 1) * 100
    sh_chg = (shares / start_shares - 1) * 100
    print(f"{name} -> EV Return: {ev_ret:+.1f}% | Share Chg: {sh_chg:+.1f}% | Per-Share Return: {ps_ret:+.1f}%")
    return ev_ret, ps_ret, sh_chg

as_ev_r, as_ps_r, _ = simulate_per_share("Amer Sports (AS)", 7.85, 17.98, 0.445, 0.18, [0.116, 0.123, 0.130], 18.0, 0.0, 0.025)
deck_ev_r, deck_ps_r, _ = simulate_per_share("Deckers (DECK)", 5.58, 11.42, -0.67, 0.06, [0.182, 0.176, 0.170], 13.0, 0.85, 0.0)

# Year-by-year DECK zero-growth buyback simulation
shares, net_debt = 100.0, -0.67
price0 = 11.42 / 100.0
fcf_annual = 5.58 * 0.1888
ev_flat = fcf_annual * 10.2
shares_hist, price_idx_hist = [100.0], [100.0]

for _ in range(3):
    net_debt -= fcf_annual * 0.15
    eq_t = ev_flat - net_debt
    shares -= (fcf_annual * 0.85) / (eq_t / shares)
    shares_hist.append(shares)
    price_idx_hist.append(((eq_t / shares) / price0) * 100)

# Plot 2-panel comparison
plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.4), dpi=150)

labels = ['Amer Sports (AS)\n(18% Growth | +7.7% Dilution)', 'Deckers (DECK)\n(6% Growth | -18.5% Buybacks)']
x, width = np.arange(len(labels)), 0.34
b1 = ax1.bar(x - width/2, [as_ev_r, deck_ev_r], width, label='3Y Business Value (EV) Return', color='#9ecae1', edgecolor='#1f77b4', linewidth=1.2)
b2 = ax1.bar(x + width/2, [as_ps_r, deck_ps_r], width, label='3Y Per-Share Equity Return\n(Incl. Cash & Buybacks/Dilution)', color='#2ca02c', edgecolor='#145214', linewidth=1.2)
for bar, c in [(b1, '#1f77b4'), (b2, '#145214')]:
    for rect in bar:
        h = rect.get_height()
        ax1.annotate(f'+{h:.1f}%', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 5),
                     textcoords='offset points', ha='center', va='bottom', fontsize=10.5, fontweight='bold', color=c)
ax1.set_title('Base Case: Business Return vs. Per-Share Return\n(Buybacks Close the 27-Point Valuation Gap)', fontsize=11.5, fontweight='bold', pad=12)
ax1.set_ylabel('3-Year Projected Return (%)', fontsize=10.5, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(labels, fontsize=9.8, fontweight='bold')
ax1.set_ylim(0, 95)
ax1.legend(frameon=True, facecolor='white', fontsize=9, loc='upper right')

years = ['Year 0\n(Today)', 'Year 1', 'Year 2', 'Year 3']
ax2_twin = ax2.twinx()
l1 = ax2.plot(years, price_idx_hist, marker='o', linewidth=2.8, markersize=8, color='#2ca02c', label='Per-Share Value Index (Left Axis)')
l2 = ax2_twin.plot(years, shares_hist, marker='s', linewidth=2.5, markersize=7, linestyle='--', color='#d62728', label='Remaining Share Count Index (Right Axis)')
for i, (px, sh) in enumerate(zip(price_idx_hist, shares_hist)):
    ax2.annotate(f'{px:.1f}', xy=(i, px), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=9.8, fontweight='bold', color='#145214')
    ax2_twin.annotate(f'{sh:.1f}', xy=(i, sh), xytext=(0, -16), textcoords='offset points', ha='center', fontsize=9.8, fontweight='bold', color='#b22222')
ax2.set_title('Deckers (DECK) at 0% Growth & Flat 10.2x Multiple\n(85% FCF Buyback Engine Alone Yields +32.1%)', fontsize=11.5, fontweight='bold', pad=12)
ax2.set_ylabel('Per-Share Value Index (Base = 100)', fontsize=10.5, fontweight='bold', color='#145214')
ax2_twin.set_ylabel('Remaining Share Count Index (Base = 100)', fontsize=10.5, fontweight='bold', color='#b22222')
ax2.set_ylim(92, 148)
ax2_twin.set_ylim(70, 112)
ax2_twin.grid(False)
ax2.legend(l1 + l2, [l.get_label() for l in l1 + l2], frameon=True, facecolor='white', fontsize=9, loc='upper center')

plt.tight_layout()
plt.savefig('buyback_impact.png', dpi=150)
