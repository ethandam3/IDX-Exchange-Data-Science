# Evaluation + App: Ethan's section (about 4 minutes)

All numbers are for the team's final model, the **LightGBM + XGBoost blend**, tested on **12,175 homes sold in April 2026**. They match Ikshit's slides.

---

## Slide 1: How accurate is the final model?

**On the slide**

| | |
|---|---|
| Typical miss (median error) | **7.1%** |
| Homes within 10% of sale price | **64%** |
| Homes within 20% of sale price | **87%** |
| Typical miss in dollars | **$64K** |
| R² | 0.922 |

**Chart:** `metrics_by_model.png` (optional)

**Say**
> "Ikshit showed which model won. My part is how good it really is, and where it works.
> On April 2026, a month the model never trained on, the typical home was priced within **7%** of what it sold for. Almost **two out of three** homes were within 10%, and **87%** within 20%. In dollars, the typical miss is about **$64,000**."

---

## Slide 2: Where it works best and worst

**On the slide**

| | Best | Worst |
|---|---|---|
| Price | $575K–$800K: **5.5%** | $1.65M+: **10.1%** |
| County | Riverside **5.7%**, San Bernardino **5.8%** | Alameda **10.0%** |
| Home age | 0–10 years: **5.0%** | 70+ years: **9.2%** |
| Size | 1,500–2,000 sq ft: **6.4%** | 3,500+ sq ft: **10.4%** |

**Chart:** `error_by_segment.png`

**Say**
> "The model is best on **typical homes**: mid-priced, newer, average size, in areas with lots of similar sales like Riverside and San Bernardino.
> It struggles with **unusual homes**: luxury, very old, very large, and pricey Bay Area markets like Alameda. Those homes have fewer similar sales to learn from, and things like renovations and views aren't in the data."

---

## Slide 3: It under-prices luxury homes

**On the slide**
- Cheapest fifth: priced **1.6% too high**
- Middle: almost **no bias**
- Priciest fifth ($1.65M+): priced **4.5% too low**

**Chart:** `price_bands.png` (point at the middle panel)

**Say**
> "We also checked whether the model leans **too high or too low**. For most homes it's balanced. But for the most expensive fifth, it comes in about **4.5% low**. The model doesn't see what makes a luxury home special, so it pulls the price toward an ordinary home. If you use this for a luxury listing, expect it to be a bit low."

---

## Slide 4: A price range, not just a number

**On the slide**
- One number hides how sure the model is
- So the app shows an **80% likely range**
- Most homes sell between **85% and 117%** of the estimate
- The range is wider for luxury homes, where the model is less sure

**Say**
> "A single price can look more certain than it really is. So with every estimate we also give a **likely range**. Eight in ten homes sold within about **15% below to 17% above** the estimate. For luxury homes the range gets wider, which is honest, because that's where the model misses most."

---

## Slide 5: The app (live demo)

**On the slide:** the three app screenshots, `app_fresno_93702.png`, `app_san_diego_92126.png` and `app_palo_alto_94301.png`.

**Demo:** the same house, 1,800 sq ft, 3 bed, 2 bath, in three ZIP codes.

| ZIP | Area | Price |
|---|---|---|
| 93702 | Fresno | about **$350K** |
| 92126 | Mira Mesa, San Diego | about **$1.15M** |
| 94301 | Palo Alto | about **$4.27M** |

**Say**
> "Finally, here's the model as an app. You enter the home's size, bedrooms, bathrooms, lot size and ZIP code, and it gives a price and a range.
> Watch what happens with the **same house** in three places: about $350K in Fresno, $1.15M in San Diego, and $4.27M in Palo Alto. Same house, 12 times the price. That's how much **location** drives home prices, which is exactly what the model learned."

---

## Wrap-up line (hand off to the conclusion)
> "So the model prices typical California homes within about 7%, tells you how sure it is, and is easy to use. Its weak spot is luxury and unusual homes."

---

### Notes for you
- The charts on slides 1–3 are Ikshit's (`figures/06_evaluation/` in https://github.com/IkshitGupta1502/IDX-Exchange-Data-Science). The 80% range and the price-band numbers come from his `results/metrics_by_segment.csv` and `results/week7_test_predictions.csv`.
- **The app demo uses your app**, a lighter 5-input version of the model, so its prices aren't exactly the blend's, and its box plot shows a 50% box and a 90% range rather than the blend's 80% range. If anyone asks: "The app uses a simplified version so you only need 5 inputs."
- The demo uses screenshots of the app, so nothing has to run live.
