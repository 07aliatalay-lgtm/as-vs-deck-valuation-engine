# Probabilistic Valuation & Strategic Teardown: Amer Sports (AS) vs. Deckers Outdoor (DECK)

A 6-layer fundamental, operational, and probabilistic valuation study comparing two global performance outdoor/footwear leaders: **Amer Sports (`NYSE: AS` — Arc'teryx, Salomon, Wilson)** and **Deckers Outdoor (`NYSE: DECK` — HOKA, UGG)**.

> **Disclaimer:** This repository is strictly for educational, financial modeling, and corporate strategy portfolio purposes. Nothing here constitutes investment advice.

---

## 1. Executive Summary
Despite operating in overlapping performance footwear and outdoor segments with ~60% gross margins, the market prices these two businesses at vastly different valuation multiples:
- **Amer Sports (`AS` — ~27.8x P/E | 21.5x EV/FCF):** Priced for aggressive retail store expansion and Asian market growth (+24–30% YoY), accepting lower current operating margins (14.7%) and higher CapEx (3.6% of revenue).
- **Deckers Outdoor (`DECK` — ~11.3x P/E | 10.2x EV/FCF):** Priced with "peak margin" skepticism despite generating more absolute Free Cash Flow ($1.05B vs. $859M), a 66.5% ROIC, a net cash balance sheet (-$670M net debt), and retiring ~7% of its share count YoY.

---

## 2. 100-Unit Financial X-Ray & Balance Sheet (TTM — Nov 2026)

| Metric | Amer Sports (`AS`) | Deckers Outdoor (`DECK`) | Strategic Read |
| :--- | :---: | :---: | :--- |
| **Revenue (TTM)** | **$7.85B** | $5.58B | AS is ~40% larger by top-line scale. |
| **Gross Margin** | **61.17%** | 58.92% | Both command technical/luxury pricing power. |
| **Operating Margin (EBIT)** | 14.69% | **23.59%** | DECK converts gross profit far more efficiently. |
| **CapEx (% of Revenue)** | 3.57% | **1.36%** | DECK runs a capital-light distribution model. |
| **Free Cash Flow (Margin)** | $859M (10.94%) | **$1.05B (18.88%)** | DECK generates more cash on a smaller revenue base. |
| **Net Debt / (Net Cash)** | +$445M (0.32x EBITDA) | **-$670M (Net Cash)** | Both maintain fortress balance sheets. |
| **ROIC** | 11.1% | **66.5%** | DECK exhibits elite capital efficiency. |

---

## 3. Segment Breakdown: Why Do Consolidated Margins Diverge?
Both companies post ~60% gross margins, yet Deckers achieves a **23.6% EBIT margin** vs. Amer Sports' **14.7%**. [segment_breakdown.py](segment_breakdown.py) breaks down full-year segment filings to expose the structural reason:

- **Amer Sports (`AS` — FY25: $6.57B):** While **Technical Apparel (Arc'teryx)** delivers luxury-tier profitability (**21.6% Adj. EBIT margin**), **Ball & Racquet (Wilson)** accounts for ~20% of revenue at just a **3.6% operating margin**, structurally dragging down consolidated profitability.
- **Deckers Outdoor (`DECK` — FY26: $5.47B):** Management has systematically phased out lower-margin legacy labels (down to 2.7% of sales). **HOKA** (47.3% of sales, up from 39.0% in FY23) and **UGG** (50.1% of sales) now form a focused, two-engine cash machine driving **97.3%** of total revenue.

![Segment Breakdown](segment_breakdown.png)

---

## 4. Monte Carlo Valuation Stress Test (10,000 Iterations)
Instead of relying on a single static price target, [monte_carlo_valuation.py](monte_carlo_valuation.py) simulates **10,000 three-year Enterprise Value (EV) scenarios** using triangular probability distributions for Annual Revenue Growth (CAGR), Year 3 FCF Margin, and Exit EV/FCF Multiple.

### Simulation Summary (3-Year Projected EV Return, Excluding Interim Cash/Buybacks)
[Sensitivity Heatmap](sensitivity_heatmap.png)
| Metric | Amer Sports (`AS`) | Deckers Outdoor (`DECK`) |
| :--- | :---: | :---: |
| **Mean 3Y EV Return** | **+57.3%** | +34.3% |
| **Median 3Y EV Return** | **+55.7%** | +33.1% |
| **10th Percentile (Downside)** | +21.0% | +3.9% |
| **90th Percentile (Upside)** | +95.6% | +66.7% |
| **Probability of Loss (<0%)** | 1.2% | 6.9% |
| **Probability of >30% Return** | 82.1% | 54.8% |

![Monte Carlo Distribution](monte_carlo_dist.png)

### 2D Sensitivity Analysis (Growth vs. Year 3 FCF Margin)
![Sensitivity Heatmap](charts/sensitivity_heatmap.png)

## 5. Reverse DCF: What Growth Is the Market Pricing In?
Instead of forecasting a single target price, [reverse_dcf.py](reverse_dcf.py) works backward from today's Enterprise Value (`AS: $18.43B`, `DECK: $10.75B`) to calculate the **5-year annual Free Cash Flow growth rate (CAGR)** required to justify current valuations (assuming a 3.0% terminal growth rate):

| Discount Rate (WACC) | Amer Sports (`AS` — 21.5x EV/FCF) | Deckers (`DECK` — 10.2x EV/FCF) |
| :--- | :---: | :---: |
| **9.0% WACC** | +8.2% / yr | -8.5% / yr |
| **10.0% WACC (Base)** | **+12.1% / yr** | **-5.3% / yr** |
| **11.0% WACC** | +15.6% / yr | -2.4% / yr |

- **Key Takeaway:** At a 10% hurdle rate, the market requires **Amer Sports** to compound FCF at **+12.1% annually** for 5 years, while pricing **Deckers** as if its FCF will **contract by -5.3% every year**—creating a wide margin of safety if Deckers merely maintains flat-to-modest growth.

![Reverse DCF](reverse_dcf.png)

---

## 6. Capital Allocation & Buyback Impact (Per-Share Return)
While Enterprise Value (EV) captures business performance, shareholders earn **per-share returns**. [buyback_impact.py](buyback_impact.py) models how **Deckers' aggressive share repurchases** (deploying 85% of FCF into buybacks) vs. **Amer Sports' growth-phase share dilution** (+2.5%/yr) reshape 3-year investor returns:

| 3-Year Base Case Metric | Amer Sports (`AS`) | Deckers (`DECK`) |
| :--- | :---: | :---: |
| **Assumed Annual Revenue Growth** | +18.0% / yr | +6.0% / yr |
| **Business Value (EV) Return Only** | **+63.8%** | +36.6% |
| **3-Year Share Count Change** | +7.7% *(Dilution)* | **-18.5%** *(Buybacks)* |
| **Total Per-Share Equity Return** | **+74.7%** *(20.4% CAGR)* | **+70.3%** *(19.4% CAGR)* |

- **The Buyback Floor:** Even under a **0% growth / flat 10.2x multiple** scenario, Deckers retiring ~21.2% of its share count over 3 years generates a **+32.1% per-share return (~9.7% CAGR)** purely from capital allocation.

![Buyback Impact](buyback_impact.png)

---

## 7. Governance, Concentration Risk & Falsification Criteria
While Amer Sports shows higher modeled upside under continuous double-digit growth, qualitative risk filters (Layer 5 & 6) highlight a key divergence:
- **China / Governance Concentration (`AS`):** Controlled by an Anta Sports-led consortium with heavy reliance on Greater China retail expansion. Geopolitical tariffs or a domestic Chinese consumer slowdown could compress both growth and exit multiples simultaneously.
- **Capital-Light Cash Compounder (`DECK`):** Does not require hyper-growth to deliver attractive per-share returns; even at mid-single-digit top-line growth (~6%), deploying ~$1B/year of FCF into share buybacks at ~10x EV/FCF creates strong downside protection.
- **Falsification Triggers (What breaks the DECK thesis?):**
  1. Gross margin falling below **55%** (indicating HOKA discounting/promotional pressure).
  2. HOKA international growth stalling while operating margin drops below **18%**.
---

## 8. Downloads & Supporting Files
- 📊 **Comparative Financial Model (Excel):** [AS_vs_DECK_Model.xlsx](AS_vs_DECK_Model.xlsx)
- 📑 **2-Page Institutional Equity Memo (PDF):** [Investment_Memo.pdf](Investment_Memo.pdf)
