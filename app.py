"""Week 9: California home price app.  Run:  streamlit run app.py
(model.joblib comes from train_model.py)"""
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="CA Home Price Estimator")

# naturalist board-game look: parchment, watercolor washes, serif type, card panels
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600&family=Lato:wght@300;400;700&display=swap');
:root { --ink: #1C2026; --paper: #FBFBFB; --grey: #F0F0F0; --rule: #C7C7C7; --muted: #737373; --green: #5DCAA5; }
.stApp { background: var(--paper); }
header[data-testid="stHeader"] { background: transparent; }
html, body, .stApp, p, label, input, div[data-baseweb] { font-family: 'Lato', Arial, sans-serif !important; color: var(--ink); }
h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif !important; font-weight: 500 !important; color: var(--ink); }
.block-container { max-width: 820px; padding-top: 2.5rem !important; }
.eyebrow { font-size: .8rem; letter-spacing: .5px; color: var(--ink); margin-bottom: -.6rem; }
.rule { border-top: 1px solid var(--ink); margin: .2rem 0 1.2rem; }
.tag { display: inline-block; background: var(--grey); padding: .1rem .5rem; font-size: 1.05rem; }
.footer { border-top: 1px solid var(--rule); margin-top: 2rem; padding-top: .4rem; font-size: .8rem; color: var(--ink); }
.card { border: 1px solid var(--rule); background: #fff; }
.card-head { background: var(--grey); border-bottom: 1px solid var(--rule); padding: .55rem 1.2rem;
  font-size: .8rem; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; color: var(--ink); }
.card-body { padding: 1.1rem 1.2rem 1.3rem; }
.price { font-family: 'Playfair Display', Georgia, serif; font-size: 3rem; font-weight: 500; color: var(--ink); line-height: 1.1; }
.sub { color: var(--muted); font-size: 1rem; margin-top: .2rem; }
.bp { position: relative; height: 46px; margin: 1.4rem 4% .2rem; }
.bp .whisker { position: absolute; top: 22px; height: 1px; background: var(--ink); }
.bp .cap { position: absolute; top: 13px; width: 1px; height: 20px; background: var(--ink); }
.bp .box { position: absolute; top: 7px; height: 32px; background: var(--green); opacity: .85; }
.bp .mid { position: absolute; top: 0; width: 3px; height: 46px; background: var(--ink); transform: translateX(-50%); }
.bp-labels { position: relative; height: 3.2rem; margin: 0 4%; color: var(--muted); font-size: .9rem; }
.bp-labels span { position: absolute; transform: translateX(-50%); white-space: nowrap; text-align: center; line-height: 1.25; }
.bp-labels b { color: var(--ink); }
.chips span { display: inline-block; margin: .8rem .4rem 0 0; padding: .15rem .65rem; background: var(--grey); font-size: .9rem; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load():
    return joblib.load("model.joblib")


m = load()
if "box" not in m:
    st.error("model.joblib is out of date. Run `python train_model.py`, then restart the app.")
    st.stop()
zips = m["zip_info"]

st.markdown('<div class="eyebrow">05&nbsp;&nbsp;Evaluation + App</div>', unsafe_allow_html=True)
st.title("California Home Price Estimator")
st.markdown('<span class="tag">Estimate any California single-family home</span><div class="rule"></div>', unsafe_allow_html=True)
st.caption("Predicts the sale price of a single-family home from CRMLS sales. "
           f"LightGBM trained on {m['trained_on']}.")

col1, col2 = st.columns(2)
living = col1.number_input("Living area (sq ft)", 300, 20000, 1800, step=50)
lot = col2.number_input("Lot size (sq ft)", 0, 500000, 6000, step=250)
beds = col1.number_input("Bedrooms", 1, 15, 3)
baths = col2.number_input("Bathrooms", 1, 15, 2)
zip_code = st.selectbox("ZIP code", zips.index, index=list(zips.index).index("92126") if "92126" in zips.index else 0,
                        format_func=lambda z: f"{z} — {zips.loc[z, 'County']} County")

# one row, built exactly like train_model.features()
info = zips.loc[zip_code]
X = pd.DataFrame([{"LivingArea": np.log1p(living), "BedroomsTotal": beds, "BathroomsTotalInteger": baths,
                   "LotSizeSquareFeet": np.log1p(lot or m["medians"]["LotSizeSquareFeet"]),
                   "ZipLat": info["ZipLat"], "ZipLon": info["ZipLon"],
                   "ZipPrice": m["prices"].get(zip_code, m["overall"])}])
X["County"] = pd.Categorical([info["County"]], categories=m["counties"])

price = float(np.exp(m["model"].predict(X)[0]))
lo, hi = price * np.exp(m["range"][0]), price * np.exp(m["range"][1])

q1, q3 = price * np.exp(m["box"][0]), price * np.exp(m["box"][1])
at = lambda v: 100 * (np.log(v) - np.log(lo)) / (np.log(hi) - np.log(lo))   # position on a log scale, lo = 0%, hi = 100%
st.markdown(f"""
<div class="card">
  <div class="card-head">Estimated Sale Price · ZIP {zip_code}</div>
  <div class="card-body">
    <div class="price">${price:,.0f}</div>
    <div class="sub">{info['County']} County · ${price / living:,.0f} per sq ft</div>
    <div class="bp">
      <div class="whisker" style="left:0%; width:100%"></div>
      <div class="cap" style="left:0%"></div><div class="cap" style="left:100%"></div>
      <div class="box" style="left:{at(q1):.1f}%; width:{at(q3) - at(q1):.1f}%"></div>
      <div class="mid" style="left:{at(price):.1f}%"></div>
    </div>
    <div class="bp-labels">
      <span style="left:0%">${lo / 1e3:,.0f}K<br>low</span>
      <span style="left:{at(q1):.1f}%">${q1 / 1e3:,.0f}K</span>
      <span style="left:{at(price):.1f}%; top:1.5rem"><b>estimate</b></span>
      <span style="left:{at(q3):.1f}%">${q3 / 1e3:,.0f}K</span>
      <span style="left:100%">${hi / 1e3:,.0f}K<br>high</span>
    </div>
    <div class="chips"><span>{living:,} sq ft</span><span>{beds} bed</span><span>{baths} bath</span><span>{lot:,} sq ft lot</span></div>
  </div>
</div>
""", unsafe_allow_html=True)
st.caption("Box: half of homes like this sell in this range. Whiskers: 9 in 10 do. Line: the estimate.")

with st.expander("How accurate is this?"):
    mt = m["metrics"]
    st.write(f"Tested on May 2026 sales the model never saw: R² **{mt['test_R2']:.3f}**, "
             f"typical error **{mt['median_pct_error']:.1%}**, and the 90% range contained the real price "
             f"**{mt['range_coverage']:.1%}** of the time. Least accurate for luxury homes, since views and "
             "finishes aren't in the data.")

st.markdown('<div class="footer">IDX Exchange · Group 76</div>', unsafe_allow_html=True)
