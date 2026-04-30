import streamlit as st
import yfinance as yf
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="🚀 Stellar Valuation",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

SPACE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Exo+2:wght@300;400;600&display=swap');

:root {
    --plasma:        #00b4d8;
    --aurora:        #48cae4;
    --stardust:      #caf0f8;
    --gold:          #ffd60a;
    --green-glow:    #00f5a0;
    --red-alert:     #ff4d6d;
    --text-primary:  #e8f4f8;
    --text-dim:      #8ab4cc;
}

.stApp {
    background: linear-gradient(160deg, #020818 0%, #050e2e 40%, #0a1628 100%);
    font-family: 'Exo 2', sans-serif;
    color: var(--text-primary);
}

.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        radial-gradient(1px 1px at 10% 15%, rgba(255,255,255,0.6) 0%, transparent 100%),
        radial-gradient(1px 1px at 25% 40%, rgba(255,255,255,0.4) 0%, transparent 100%),
        radial-gradient(1px 1px at 50% 10%, rgba(255,255,255,0.5) 0%, transparent 100%),
        radial-gradient(1px 1px at 75% 55%, rgba(255,255,255,0.3) 0%, transparent 100%),
        radial-gradient(1px 1px at 90% 25%, rgba(255,255,255,0.6) 0%, transparent 100%),
        radial-gradient(1px 1px at 35% 80%, rgba(255,255,255,0.4) 0%, transparent 100%),
        radial-gradient(1px 1px at 60% 70%, rgba(255,255,255,0.5) 0%, transparent 100%),
        radial-gradient(1px 1px at 80% 90%, rgba(255,255,255,0.3) 0%, transparent 100%);
    pointer-events: none;
    z-index: 0;
    animation: twinkle 6s infinite alternate;
}

@keyframes twinkle { 0% { opacity:0.6; } 100% { opacity:1.0; } }

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020d24 0%, #030f2a 100%);
    border-right: 1px solid rgba(0,180,216,0.25);
}
section[data-testid="stSidebar"] * { color: var(--text-primary) !important; }

h1,h2,h3 { font-family:'Orbitron',monospace !important; letter-spacing:0.05em; }

[data-testid="metric-container"] {
    background: linear-gradient(135deg,rgba(13,59,110,0.6),rgba(5,14,46,0.8));
    border: 1px solid rgba(0,180,216,0.3);
    border-radius: 12px; padding:16px;
    box-shadow: 0 0 20px rgba(0,180,216,0.1);
}
[data-testid="metric-container"] label {
    color:var(--aurora) !important; font-family:'Orbitron',monospace !important;
    font-size:0.7rem !important; letter-spacing:0.1em !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color:var(--gold) !important; font-family:'Orbitron',monospace !important; font-size:1.4rem !important;
}

.stDataFrame { border:1px solid rgba(0,180,216,0.2) !important; border-radius:8px !important; }

details {
    background:rgba(13,59,110,0.25) !important; border:1px solid rgba(0,180,216,0.2) !important;
    border-radius:10px !important; padding:4px 12px !important; margin:8px 0 !important;
}
details summary {
    color:var(--aurora) !important; font-family:'Orbitron',monospace !important;
    font-size:0.8rem !important; letter-spacing:0.08em !important; cursor:pointer;
}

.stButton > button {
    background:linear-gradient(135deg,#0d3b6e,#1e6ab4) !important;
    color:var(--stardust) !important; border:1px solid var(--plasma) !important;
    border-radius:8px !important; font-family:'Orbitron',monospace !important;
    font-size:0.75rem !important; letter-spacing:0.08em !important; transition:all 0.3s ease !important;
}
.stButton > button:hover {
    background:linear-gradient(135deg,#1e6ab4,#00b4d8) !important;
    box-shadow:0 0 18px rgba(0,180,216,0.5) !important; transform:translateY(-1px) !important;
}

.stNumberInput input, .stTextInput input {
    background:rgba(10,22,40,0.8) !important; border:1px solid rgba(0,180,216,0.3) !important;
    border-radius:6px !important; color:var(--stardust) !important;
}

.stellar-card {
    background:linear-gradient(135deg,rgba(13,59,110,0.35),rgba(5,14,46,0.7));
    border:1px solid rgba(0,180,216,0.25); border-radius:14px; padding:20px 24px; margin:12px 0;
    box-shadow:0 4px 24px rgba(0,0,0,0.4),inset 0 1px 0 rgba(0,180,216,0.1);
}
.stellar-card-gold {
    background:linear-gradient(135deg,rgba(60,40,0,0.5),rgba(5,14,46,0.7));
    border:1px solid rgba(255,214,10,0.4); border-radius:14px; padding:20px 24px; margin:12px 0;
}
.stellar-card-green {
    background:linear-gradient(135deg,rgba(0,60,30,0.4),rgba(5,14,46,0.7));
    border:1px solid rgba(0,245,160,0.35); border-radius:14px; padding:20px 24px; margin:12px 0;
}
.stellar-card-red {
    background:linear-gradient(135deg,rgba(60,0,20,0.4),rgba(5,14,46,0.7));
    border:1px solid rgba(255,77,109,0.35); border-radius:14px; padding:20px 24px; margin:12px 0;
}

.mode-banner-easy {
    background:linear-gradient(135deg,rgba(0,100,60,0.5),rgba(5,14,46,0.8));
    border:1px solid rgba(0,245,160,0.4); border-radius:10px; padding:10px 20px;
    margin-bottom:16px; text-align:center; font-family:'Orbitron',monospace;
    color:var(--green-glow); font-size:0.8rem; letter-spacing:0.1em;
}
.mode-banner-pro {
    background:linear-gradient(135deg,rgba(100,60,0,0.5),rgba(5,14,46,0.8));
    border:1px solid rgba(255,214,10,0.4); border-radius:10px; padding:10px 20px;
    margin-bottom:16px; text-align:center; font-family:'Orbitron',monospace;
    color:var(--gold); font-size:0.8rem; letter-spacing:0.1em;
}
.title-glow {
    font-family:'Orbitron',monospace; font-size:2.4rem; font-weight:900;
    background:linear-gradient(90deg,#00b4d8,#caf0f8,#ffd60a);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text; letter-spacing:0.06em; line-height:1.2;
}
.indicator-dot {
    display:inline-block; width:12px; height:12px; border-radius:50%;
    margin-left:6px; vertical-align:middle;
}
.dot-green { background:#00f5a0; box-shadow:0 0 6px #00f5a0; }
.dot-red   { background:#ff4d6d; box-shadow:0 0 6px #ff4d6d; }
.dot-neutral { background:#8ab4cc; }
.live-note {
    font-size:0.68rem; color:#8ab4cc; font-style:italic; margin-top:2px; padding-left:2px;
}
</style>
"""
st.markdown(SPACE_CSS, unsafe_allow_html=True)

# ── Name→Ticker lookup ──
NAME_TO_TICKER = {
    "apple":"AAPL","microsoft":"MSFT","google":"GOOGL","alphabet":"GOOGL",
    "amazon":"AMZN","tesla":"TSLA","meta":"META","facebook":"META",
    "nvidia":"NVDA","netflix":"NFLX","disney":"DIS","walmart":"WMT",
    "jpmorgan":"JPM","jp morgan":"JPM","visa":"V","mastercard":"MA",
    "berkshire":"BRK-B","johnson":"JNJ","johnson and johnson":"JNJ",
    "procter":"PG","procter and gamble":"PG","coca cola":"KO","cocacola":"KO",
    "exxon":"XOM","chevron":"CVX","pfizer":"PFE","unitedhealth":"UNH",
    "home depot":"HD","homedepot":"HD","salesforce":"CRM","adobe":"ADBE",
    "intel":"INTC","amd":"AMD","qualcomm":"QCOM","broadcom":"AVGO",
    "paypal":"PYPL","uber":"UBER","airbnb":"ABNB","spotify":"SPOT",
    "snap":"SNAP","pinterest":"PINS","shopify":"SHOP","square":"SQ",
    "block":"SQ","palantir":"PLTR","boeing":"BA","caterpillar":"CAT",
    "deere":"DE","john deere":"DE","ford":"F","general motors":"GM",
    "gm":"GM","starbucks":"SBUX","mcdonalds":"MCD","mcdonald's":"MCD",
    "nike":"NKE","lululemon":"LULU","target":"TGT","costco":"COST",
    "bank of america":"BAC","bofa":"BAC","wells fargo":"WFC",
    "goldman":"GS","goldman sachs":"GS","morgan stanley":"MS",
    "att":"T","verizon":"VZ","t-mobile":"TMUS","tmobile":"TMUS",
}

def resolve_ticker(raw):
    lower = raw.strip().lower()
    if lower in NAME_TO_TICKER:
        return NAME_TO_TICKER[lower]
    for name, ticker in NAME_TO_TICKER.items():
        if lower in name or name in lower:
            return ticker
    return raw.upper().strip()

def suggest_ticker(raw):
    lower  = raw.strip().lower()
    raw_up = raw.upper().strip()
    best, score = None, 0.0
    for name, ticker in NAME_TO_TICKER.items():
        common = sum(1 for a,b in zip(lower,name) if a==b)
        s = common/max(len(lower),len(name))
        if s > score:
            score, best = s, (name.title(), ticker)
    for kt in set(NAME_TO_TICKER.values()):
        common = sum(1 for a,b in zip(raw_up,kt) if a==b)
        s = common/max(len(raw_up),len(kt))
        if s > score:
            score = s
            rev = [n for n,t in NAME_TO_TICKER.items() if t==kt]
            best = (rev[0].title() if rev else kt, kt)
    return best if score > 0.5 else None

@st.cache_data(ttl=60)
def fetch_stock_data(ticker):
    try:
        t    = yf.Ticker(ticker.upper().strip())
        info = t.info
        if not info or (info.get("regularMarketPrice") is None and info.get("currentPrice") is None):
            return None, f"Ticker '{ticker}' not found."
        return info, None
    except Exception as e:
        return None, str(e)

@st.cache_data(ttl=60)
def fetch_financials(ticker):
    try:
        t = yf.Ticker(ticker.upper().strip())
        return t.financials, t.cashflow, t.balance_sheet, None
    except Exception as e:
        return None, None, None, str(e)

def safe_get(info, *keys, default=None):
    for k in keys:
        v = info.get(k)
        if v is not None and v != 0:
            return v
    return default

def fmt_billions(v):
    if v is None: return "N/A"
    if abs(v)>=1e12: return f"${v/1e12:.2f}T"
    if abs(v)>=1e9:  return f"${v/1e9:.2f}B"
    if abs(v)>=1e6:  return f"${v/1e6:.2f}M"
    return f"${v:,.0f}"

def pct(v):
    return f"{v*100:.2f}%" if v is not None else "N/A"

def compute_live_defaults(info):
    """Pull live values to use as smart defaults."""
    beta        = safe_get(info,"beta",default=1.0) or 1.0
    rf          = 0.045
    mrp         = 0.055
    ke          = rf + beta * mrp
    oper_margin = safe_get(info,"operatingMargins",default=None)
    rev_growth  = safe_get(info,"revenueGrowth","earningsGrowth",default=None)
    tax_est     = 0.21
    defaults = {
        "growth_rate_pct":     round((rev_growth*100) if rev_growth else 8.0, 1),
        "wacc_pct":            round(ke*100, 1),
        "terminal_growth_pct": 2.5,
        "projection_years":    5,
        "ebit_margin_pct":     round((oper_margin*100) if oper_margin and oper_margin>0 else 20.0, 1),
        "tax_rate_pct":        21.0,
        "reinvest_rate_pct":   40.0,
    }
    capm_detail = {"beta": beta, "rf": rf, "mrp": mrp, "ke": ke}
    return defaults, capm_detail

# ── Session state init ──
HARDCODED_DEFAULTS = {
    "growth_rate_pct":8.0,"wacc_pct":10.0,"terminal_growth_pct":2.5,
    "projection_years":5,"ebit_margin_pct":25.0,"tax_rate_pct":21.0,"reinvest_rate_pct":40.0,
}
PARAM_KEYS = list(HARDCODED_DEFAULTS.keys())

for k,v in HARDCODED_DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v
if "last_ticker"    not in st.session_state: st.session_state.last_ticker    = ""
if "live_defaults"  not in st.session_state: st.session_state.live_defaults  = None
if "lock_values"    not in st.session_state: st.session_state.lock_values    = False
if "pending_reset"  not in st.session_state: st.session_state.pending_reset  = False
if "capm_detail"    not in st.session_state: st.session_state.capm_detail    = None
if "raw_input_prev" not in st.session_state: st.session_state.raw_input_prev = ""
if "_apply_now"     not in st.session_state: st.session_state._apply_now     = None

def apply_pending():
    """Called at very TOP of each run, BEFORE any widget renders.
    Sets session state keys directly. Because sliders use key=data_key,
    setting data_key before the sidebar renders means the slider reads
    the new value and physically moves to it. No error because the widget
    hasn't been instantiated yet on this run."""
    pending = st.session_state._apply_now
    if pending:
        for k, v in pending.items():
            st.session_state[k] = v
        st.session_state._apply_now = None

# Run IMMEDIATELY before anything else — especially before sidebar renders
apply_pending()

# ────────────────────────────────────────────────
# SIDEBAR
# ────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:10px 0 6px;'>
        <div style='font-family:Orbitron,monospace;font-size:1.3rem;font-weight:900;
                    background:linear-gradient(90deg,#00b4d8,#ffd60a);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
            🚀 STELLAR</div>
        <div style='font-family:Orbitron,monospace;font-size:0.6rem;color:#8ab4cc;
                    letter-spacing:0.2em;margin-top:2px;'>VALUATION ENGINE</div>
    </div>
    <hr style='border-color:rgba(0,180,216,0.2)!important;'>
    """, unsafe_allow_html=True)

    st.markdown("##### ⚡ ANALYSIS MODE")
    mode   = st.radio("",["🟢  EASY MODE  (Student / Beginner)","🌟  PRO MODE  (Advanced Analyst)"],
                      index=0)
    is_pro = "PRO" in mode
    st.markdown("---")

    st.markdown("##### 🔭 STOCK SEARCH")
    st.markdown("<div style='font-size:0.72rem;color:#8ab4cc;'>Enter ticker (AAPL) or company name (Apple, Microsoft)</div>",
                unsafe_allow_html=True)
    raw_input       = st.text_input("Stock Ticker or Company Name",
                                    value=st.session_state.get("raw_input_prev",""),
                                    key="raw_input_widget")
    resolved_ticker = resolve_ticker(raw_input)
    refresh_clicked = st.button("🔄  REFRESH DATA", use_container_width=True)

    # Lock checkbox
    st.markdown("---")
    lock_values = st.checkbox(
        "🔒 Lock These Values (don't auto-update when ticker changes)",
        value=st.session_state.lock_values,
        help="When locked, switching tickers won't change your assumptions. A live-data note will appear next to each slider."
    )
    st.session_state.lock_values = lock_values
    st.markdown("---")

    st.markdown("##### ⚙️ ASSUMPTION CONTROLS")
    reset_clicked = st.button("🔁  RESET TO LIVE DEFAULTS", use_container_width=True)
    st.markdown("---")

    with st.expander("ℹ️ What are these inputs?", expanded=False):
        st.markdown("""
**Projection Years** — How many years of explicit forecasting before terminal value.
**Revenue Growth** — Expected annual revenue growth rate.
**EBIT Margin** — Operating profit as % of revenue.
**Tax Rate** — Corporate tax rate (~21% US federal).
**Reinvestment Rate** — % of NOPAT reinvested to fund growth.
**WACC** — Weighted Average Cost of Capital. Discount rate for future cash flows.
**Terminal Growth** — Long-run perpetual growth rate (≤ GDP ~2.5%).
        """)

    # ── param_input ──
    # Slider uses key=key (the data key directly).
    # apply_pending() sets st.session_state[key] BEFORE sidebar renders this run.
    # Streamlit allows this because widget hasn't instantiated yet.
    # Result: slider physically moves to match the new value. ✅
    def param_input(label, key, min_val, max_val, step, is_int=False, live_val=None):
        # Clamp stored value to valid slider range
        raw = st.session_state.get(key, min_val)
        if is_int:
            st.session_state[key] = int(max(int(min_val), min(int(max_val), int(raw))))
        else:
            st.session_state[key] = float(max(float(min_val), min(float(max_val), float(raw))))

        st.markdown(f"**{label}**")

        if is_pro:
            num_val = st.session_state[key]
            if is_int:
                typed = int(st.number_input(
                    "Type value", min_value=int(min_val), max_value=int(max_val),
                    value=int(num_val), step=int(step), label_visibility="collapsed"
                ))
            else:
                typed = float(st.number_input(
                    "Type value", min_value=float(min_val), max_value=float(max_val),
                    value=float(num_val), step=float(step), format="%.2f",
                    label_visibility="collapsed"
                ))
            if abs(float(typed) - float(st.session_state[key])) > 0.0001:
                st.session_state._apply_now = {k: st.session_state[k] for k in PARAM_KEYS}
                st.session_state._apply_now[key] = typed
                st.rerun()

        if is_int:
            st.slider("", min_value=int(min_val), max_value=int(max_val),
                      step=int(step), key=key, label_visibility="collapsed")
        else:
            st.slider("", min_value=float(min_val), max_value=float(max_val),
                      step=float(step), key=key, label_visibility="collapsed")

        final_val = float(st.session_state[key])
        if live_val is not None and lock_values:
            diff = final_val - live_val
            if not is_int:
                dot = ('<span class="indicator-dot dot-neutral"></span>' if abs(diff) < 0.5
                       else '<span class="indicator-dot dot-red"></span>' if diff > 0
                       else '<span class="indicator-dot dot-green"></span>')
                st.markdown(
                    f'<div class="live-note">Live data: <b>{live_val:.1f}%</b>{dot}</div>',
                    unsafe_allow_html=True)

        return st.session_state[key]

    # Get live defaults for indicator dots
    ld = st.session_state.live_defaults or {}

    # ── GROUP 1: Projection Settings ──
    st.markdown("##### 📅 PROJECTION SETTINGS")
    st.markdown("<div style='font-size:0.68rem;color:#8ab4cc;margin-bottom:6px;'>Time horizon of your forecast</div>", unsafe_allow_html=True)
    projection_years    = param_input("📅 Projection Years", "projection_years",
                                      1, 20, 1, is_int=True,
                                      live_val=ld.get("projection_years"))
    growth_rate_pct     = param_input("📈 Revenue Growth Rate (%)", "growth_rate_pct",
                                      -20.0, 150.0, 0.5,
                                      live_val=ld.get("growth_rate_pct"))

    st.markdown("---")

    # ── GROUP 2: Profitability Assumptions ──
    st.markdown("##### 💰 PROFITABILITY ASSUMPTIONS")
    st.markdown("<div style='font-size:0.68rem;color:#8ab4cc;margin-bottom:6px;'>Income statement flow: Margin → Tax → Reinvestment → FCF</div>", unsafe_allow_html=True)
    ebit_margin_pct     = param_input("🏭 EBIT Margin (%)", "ebit_margin_pct",
                                      -50.0, 80.0, 0.5,
                                      live_val=ld.get("ebit_margin_pct"))
    tax_rate_pct        = param_input("🏛️ Tax Rate (%)", "tax_rate_pct",
                                      0.0, 40.0, 0.5,
                                      live_val=ld.get("tax_rate_pct"))
    reinvest_rate_pct   = param_input("🔁 Reinvestment Rate (%)", "reinvest_rate_pct",
                                      0.0, 150.0, 5.0,
                                      live_val=ld.get("reinvest_rate_pct"))

    st.markdown("---")

    # ── GROUP 3: Discount & Terminal Assumptions ──
    st.markdown("##### 📉 DISCOUNT & TERMINAL")
    st.markdown("<div style='font-size:0.68rem;color:#8ab4cc;margin-bottom:6px;'>How future cash flows are valued today</div>", unsafe_allow_html=True)
    wacc_pct            = param_input("💰 WACC (%)", "wacc_pct",
                                      1.0, 40.0, 0.5,
                                      live_val=ld.get("wacc_pct"))
    terminal_growth_pct = param_input("🌍 Terminal Growth Rate (%)", "terminal_growth_pct",
                                      -5.0, 5.0, 0.25,
                                      live_val=ld.get("terminal_growth_pct"))

    if is_pro:
        st.markdown("---")
        st.markdown("##### 🛸 PRO: SENSITIVITY ANALYSIS")
        run_sensitivity = st.checkbox("Run Sensitivity Analysis", value=True)
        st.markdown("---")
        st.markdown("##### 🛸 PRO: CUSTOM BALANCE SHEET")
        use_custom_bs = st.checkbox("Override Balance Sheet Inputs", value=False)
        custom_debt   = st.number_input("Total Debt ($M)",         value=0.0, min_value=0.0, step=100.0)*1e6 if use_custom_bs else None
        custom_cash   = st.number_input("Cash & Equivalents ($M)", value=0.0, min_value=0.0, step=100.0)*1e6 if use_custom_bs else None
        custom_shares = st.number_input("Shares Outstanding (M)",  value=0.0, min_value=0.0, step=10.0) *1e6 if use_custom_bs else None
    else:
        run_sensitivity=False; use_custom_bs=False
        custom_debt=custom_cash=custom_shares=None

    st.markdown("---")
    st.markdown("""
    <div style='font-family:Exo 2,sans-serif;font-size:0.65rem;color:#8ab4cc;text-align:center;'>
        Data via Yahoo Finance · yfinance<br>FINA 4011/5011 · Group Project 2<br>
        <span style='color:#ffd60a;'>🚀 Marquette University</span>
    </div>""", unsafe_allow_html=True)

# ── Title ──
st.markdown("""
<div style='text-align:center;padding:20px 0 10px;'>
    <div class='title-glow'>🚀 STELLAR VALUATION</div>
    <div style='font-family:Exo 2,sans-serif;color:#8ab4cc;font-size:0.9rem;
                letter-spacing:0.15em;margin-top:4px;'>
        EQUITY INTRINSIC VALUE · DCF ANALYSIS ENGINE</div>
</div>""", unsafe_allow_html=True)

if is_pro:
    st.markdown("""<div class='mode-banner-pro'>
        🌟 PRO MODE — TYPE VALUES OR USE SLIDERS · BOTH ARE MASTERS · FULL CONTROL UNLOCKED
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class='mode-banner-easy'>
        🟢 EASY MODE — USE SLIDERS TO ADJUST ASSUMPTIONS · STUDENT-FRIENDLY INTERFACE
    </div>""", unsafe_allow_html=True)

# ── Fetch data ──
ticker_input   = resolved_ticker
ticker_changed = (ticker_input != st.session_state.last_ticker)

# Blank input — show welcome prompt
if not raw_input.strip():
    st.markdown("---")
    st.markdown("""
    <div class='stellar-card' style='text-align:center; padding:50px 30px;'>
        <div style='font-family:Orbitron,monospace; font-size:1.6rem; font-weight:900;
                    color:#00b4d8; margin-bottom:16px;'>🔭 ENTER A STOCK TO BEGIN</div>
        <div style='font-size:0.9rem; color:#8ab4cc; line-height:1.8;'>
            Type a ticker or company name in the sidebar to load live data.<br>
            <b style='color:#caf0f8;'>Examples:</b> AAPL, MSFT, TSLA, GOOGL, NVDA, AMZN<br>
            <b style='color:#caf0f8;'>Or by name:</b> Apple, Microsoft, Tesla, Google
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

if refresh_clicked or ticker_changed:
    st.cache_data.clear()

with st.spinner(f"🛸 Scanning market data for {ticker_input}..."):
    info, err = fetch_stock_data(ticker_input)
    income_stmt, cashflow, balance_sheet, fin_err = fetch_financials(ticker_input)

if err:
    st.error(f"❌ Could not retrieve data for **{raw_input}**.")
    suggestion = suggest_ticker(raw_input)
    if suggestion:
        sug_name, sug_ticker = suggestion
        col_a, col_b = st.columns([3,1])
        with col_a: st.warning(f"🤔 Did you mean **{sug_name}** ({sug_ticker})?")
        with col_b:
            if st.button(f"✅ Use {sug_ticker}"):
                st.session_state.raw_input_prev = sug_ticker
                st.session_state.last_ticker    = ""
                st.rerun()
    else:
        st.info("💡 Try: AAPL, MSFT, TSLA, AMZN, GOOGL, META, NVDA")
    st.stop()

# ── Ticker changed: schedule defaults via _apply_now, then rerun ──
# On rerun: apply_pending() fires at top of script BEFORE sidebar renders,
# deletes sl_ keys, sets data keys. Sliders then re-initialize from value= arg.
if ticker_changed:
    live_defs, capm_det = compute_live_defaults(info)
    st.session_state.live_defaults  = live_defs
    st.session_state.capm_detail    = capm_det
    st.session_state.last_ticker    = ticker_input
    st.session_state.raw_input_prev = raw_input
    if not st.session_state.lock_values:
        st.session_state._apply_now = live_defs   # applied by apply_pending() on next run
        st.rerun()

# ── Reset: schedule via _apply_now then rerun ──
if reset_clicked:
    ld2 = st.session_state.live_defaults or HARDCODED_DEFAULTS
    if st.session_state.lock_values:
        st.session_state.pending_reset = True
    else:
        st.session_state._apply_now = ld2
        st.rerun()

@st.dialog("🔒 Confirm Reset")
def reset_confirm_dialog():
    company_name_tmp = safe_get(info, "longName", "shortName", default=ticker_input)
    st.markdown(f"""
    <div style='text-align:center; padding:10px 0;'>
        <div style='font-size:1.5rem; margin-bottom:10px;'>⚠️</div>
        <div style='font-family:Orbitron,monospace; font-size:0.85rem; color:#ffd60a;
                    margin-bottom:12px;'>RESET ASSUMPTIONS?</div>
        <div style='font-size:0.82rem; color:#caf0f8; line-height:1.6;'>
            This will reset all sliders to<br>
            <b style='color:#00b4d8;'>{company_name_tmp} ({ticker_input})</b> live defaults.<br>
            Your custom values will be lost.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Yes, Reset", use_container_width=True, type="primary"):
            ld2 = st.session_state.live_defaults or HARDCODED_DEFAULTS
            st.session_state._apply_now    = ld2
            st.session_state.lock_values   = False
            st.session_state.pending_reset = False
            st.rerun()
    with col2:
        if st.button("❌ Keep My Values", use_container_width=True):
            st.session_state.pending_reset = False
            st.rerun()

if st.session_state.pending_reset:
    reset_confirm_dialog()

# ── Parse live data ──
company_name   = safe_get(info,"longName","shortName",default=ticker_input)
current_price  = safe_get(info,"currentPrice","regularMarketPrice",default=0.0)
market_cap     = safe_get(info,"marketCap",default=None)
sector         = safe_get(info,"sector",default="N/A")
industry       = safe_get(info,"industry",default="N/A")
beta           = safe_get(info,"beta",default=1.0)
pe_ratio       = safe_get(info,"trailingPE","forwardPE",default=None)
pb_ratio       = safe_get(info,"priceToBook",default=None)
ev_ebitda      = safe_get(info,"enterpriseToEbitda",default=None)
revenue_ttm    = safe_get(info,"totalRevenue",default=None)
gross_margin   = safe_get(info,"grossMargins",default=None)
oper_margin    = safe_get(info,"operatingMargins",default=None)
profit_margin  = safe_get(info,"profitMargins",default=None)
rev_growth     = safe_get(info,"revenueGrowth","earningsGrowth",default=None)
total_debt     = safe_get(info,"totalDebt",default=0.0) or 0.0
total_cash     = safe_get(info,"totalCash",default=0.0) or 0.0
shares_out     = safe_get(info,"sharesOutstanding",default=None)
analyst_target = safe_get(info,"targetMeanPrice",default=None)
week52_high    = safe_get(info,"fiftyTwoWeekHigh",default=None)
week52_low     = safe_get(info,"fiftyTwoWeekLow",default=None)
dividend_yield = safe_get(info,"dividendYield",default=None)
description    = safe_get(info,"longBusinessSummary",default="No description available.")

if is_pro and use_custom_bs:
    total_debt  = custom_debt   if custom_debt   else total_debt
    total_cash  = custom_cash   if custom_cash   else total_cash
    shares_out  = custom_shares if custom_shares else shares_out

if raw_input.strip().upper() != ticker_input:
    st.info(f"🔍 Showing results for **{company_name}** ({ticker_input}) — matched from '{raw_input}'")

if st.session_state.lock_values and ticker_changed:
    st.info(f"🔒 Values are locked. Live data for **{company_name}** loaded but your assumptions were kept. Check sidebar for live-data notes.")

# ── Company Overview ──
st.markdown("---")
st.markdown("## 🌌 Company Overview")
col_logo, col_info, col_price = st.columns([1,2,1.5])
with col_logo:
    st.markdown(f"""
    <div class='stellar-card' style='text-align:center;padding:28px 16px;'>
        <div style='font-family:Orbitron,monospace;font-size:2rem;font-weight:900;color:#00b4d8;'>{ticker_input.upper()}</div>
        <div style='font-size:0.75rem;color:#8ab4cc;margin-top:6px;'>{sector}</div>
        <div style='font-size:0.65rem;color:#567;margin-top:2px;'>{industry}</div>
    </div>""", unsafe_allow_html=True)
with col_info:
    st.markdown(f"""
    <div class='stellar-card'>
        <div style='font-family:Orbitron,monospace;font-size:1rem;font-weight:700;color:#caf0f8;margin-bottom:10px;'>{company_name}</div>
        <div style='font-size:0.78rem;color:#8ab4cc;line-height:1.6;'>
            {description[:380]+'...' if len(description)>380 else description}</div>
    </div>""", unsafe_allow_html=True)
with col_price:
    st.markdown(f"""
    <div class='stellar-card-gold' style='text-align:center;'>
        <div style='font-size:0.65rem;font-family:Orbitron,monospace;color:#ffd60a;letter-spacing:0.15em;'>CURRENT PRICE</div>
        <div style='font-family:Orbitron,monospace;font-size:2.2rem;font-weight:900;color:#00f5a0;margin:8px 0;'>${current_price:,.2f}</div>
        <div style='font-size:0.7rem;color:#8ab4cc;'>
            52W: ${f"{week52_low:,.2f}" if week52_low else "N/A"} — ${f"{week52_high:,.2f}" if week52_high else "N/A"}</div>
        {f'<div style="font-size:0.7rem;color:#ffd60a;margin-top:6px;">🎯 Analyst Target: ${analyst_target:,.2f}</div>' if analyst_target else ''}
    </div>""", unsafe_allow_html=True)

st.markdown("### 📊 Key Market Statistics")
kc1,kc2,kc3,kc4,kc5,kc6 = st.columns(6)
with kc1: st.metric("Market Cap",    fmt_billions(market_cap))
with kc2: st.metric("P/E Ratio",     f"{pe_ratio:.1f}x"  if pe_ratio  else "N/A")
with kc3: st.metric("P/B Ratio",     f"{pb_ratio:.2f}x"  if pb_ratio  else "N/A")
with kc4: st.metric("EV/EBITDA",     f"{ev_ebitda:.1f}x" if ev_ebitda else "N/A")
with kc5: st.metric("Beta (Risk)",   f"{beta:.2f}"        if beta      else "N/A")
with kc6: st.metric("Revenue (TTM)", fmt_billions(revenue_ttm))

if is_pro:
    st.markdown("### 🔬 Margin Analysis")
    mc1,mc2,mc3,mc4 = st.columns(4)
    with mc1: st.metric("Gross Margin",     pct(gross_margin))
    with mc2: st.metric("Operating Margin", pct(oper_margin))
    with mc3: st.metric("Net Margin",       pct(profit_margin))
    with mc4: st.metric("Dividend Yield",   pct(dividend_yield) if dividend_yield else "None")
    with st.expander("📚 PRO: What do these ratios mean?"):
        st.markdown("""
| Ratio | Formula | What It Tells You |
|---|---|---|
| **P/E** | Price / EPS | How much investors pay per $1 of earnings |
| **P/B** | Price / Book Value per Share | Market premium vs accounting value |
| **EV/EBITDA** | Enterprise Value / EBITDA | Enterprise-wide profitability multiple |
| **Beta** | Covariance vs S&P 500 | Beta >1 = more volatile than market |
| **Gross Margin** | (Revenue - COGS) / Revenue | Pricing power and efficiency |
| **Operating Margin** | EBIT / Revenue | Core business profitability |
        """)

# ── Assumption Review + CAPM ──
st.markdown("---")
st.markdown("## 🔭 Your Valuation Assumptions")

margin_note = (f"Live EBIT margin: **{oper_margin*100:.1f}%** · Your input: **{ebit_margin_pct:.1f}%**"
               if oper_margin and oper_margin>0
               else f"No live margin available. Your input: **{ebit_margin_pct:.1f}%**")
growth_note = (f"Latest reported revenue growth: **{rev_growth*100:.1f}%** · Your assumption: **{growth_rate_pct:.1f}%**"
               if rev_growth and rev_growth!=0
               else f"Revenue growth not available. Your assumption: **{growth_rate_pct:.1f}%**")

ac1,ac2 = st.columns(2)
with ac1:
    st.markdown(f"""
    <div class='stellar-card'>
        <div style='font-family:Orbitron,monospace;font-size:0.7rem;color:#00b4d8;margin-bottom:10px;'>📡 LIVE DATA vs YOUR INPUTS</div>
        <div style='font-size:0.8rem;color:#caf0f8;margin-bottom:6px;'>📈 {growth_note}</div>
        <div style='font-size:0.8rem;color:#caf0f8;'>🏭 {margin_note}</div>
    </div>""", unsafe_allow_html=True)
with ac2:
    st.markdown(f"""
    <div class='stellar-card'>
        <div style='font-family:Orbitron,monospace;font-size:0.7rem;color:#00b4d8;margin-bottom:10px;'>⚙️ MODEL PARAMETERS</div>
        <table style='font-size:0.78rem;color:#caf0f8;width:100%;border-collapse:collapse;'>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>Revenue Growth</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{growth_rate_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>WACC</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{wacc_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>EBIT Margin</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{ebit_margin_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>Tax Rate</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{tax_rate_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>Reinvestment Rate</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{reinvest_rate_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>Terminal Growth</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{terminal_growth_pct:.1f}%</td></tr>
            <tr><td style='padding:3px 0;color:#8ab4cc;'>Projection Years</td><td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;'>{projection_years}</td></tr>
        </table>
    </div>""", unsafe_allow_html=True)

# CAPM Breakdown expander
with st.expander("📐 WACC / CAPM Calculation — How Was Your WACC Derived?", expanded=False):
    cd = st.session_state.capm_detail
    if cd:
        b_v  = cd["beta"]
        rf_v = cd["rf"]
        mr_v = cd["mrp"]
        ke_v = cd["ke"]
        st.markdown(f"""
**CAPM Formula:** `Cost of Equity (Ke) = Risk-Free Rate (Rf) + Beta (β) × Market Risk Premium (MRP)`

| Component | Value | Source / Explanation |
|---|---|---|
| **Risk-Free Rate (Rf)** | {rf_v*100:.1f}% | Current US 10-Year Treasury yield — the return with zero risk |
| **Beta (β)** | {b_v:.2f} | {ticker_input} volatility vs S&P 500. Beta>1 = more volatile than market |
| **Market Risk Premium (MRP)** | {mr_v*100:.1f}% | Historical excess return of stocks over risk-free rate |
| **Cost of Equity (Ke)** | **{ke_v*100:.1f}%** | = {rf_v*100:.1f}% + {b_v:.2f} × {mr_v*100:.1f}% |
| **Your WACC Input** | **{wacc_pct:.1f}%** | Your current setting (CAPM gives equity cost only — WACC blends debt too) |

> 💡 **Why is WACC different from Ke?** WACC blends the cost of equity AND the after-tax cost of debt, weighted by capital structure.
> For a pure equity company, WACC ≈ Ke. For leveraged companies, WACC is typically lower because debt is cheaper than equity (interest is tax-deductible).

> 📚 **Easy Mode Tip:** If you're unsure what WACC to use, the CAPM-derived Ke of **{ke_v*100:.1f}%** is a reasonable starting point for {ticker_input}.
        """)
    else:
        st.info("Load a ticker to see the CAPM breakdown.")

# ── Compute live assumption benchmark for health score ──
ld_ref = st.session_state.live_defaults or {}

def get_indicator(user_val, live_val, higher_is_aggressive=True):
    if live_val is None: return "⚪", "neutral", "No live benchmark available"
    diff = user_val - live_val
    threshold = 1.0
    if abs(diff) < threshold:
        return "🟡", "balanced", f"Close to live data ({live_val:.1f})"
    if (diff > 0) == higher_is_aggressive:
        return "🔴", "aggressive", f"{'Above' if diff>0 else 'Below'} live data ({live_val:.1f}) — more aggressive"
    return "🟢", "conservative", f"{'Below' if diff<0 else 'Above'} live data ({live_val:.1f}) — more conservative"

indicators = {
    "Revenue Growth": get_indicator(growth_rate_pct, ld_ref.get("growth_rate_pct"), higher_is_aggressive=True),
    "WACC":           get_indicator(wacc_pct,         ld_ref.get("wacc_pct"),         higher_is_aggressive=False),
    "EBIT Margin":    get_indicator(ebit_margin_pct,  ld_ref.get("ebit_margin_pct"),  higher_is_aggressive=True),
    "Terminal Growth":get_indicator(terminal_growth_pct, ld_ref.get("terminal_growth_pct"), higher_is_aggressive=True),
}

green_count  = sum(1 for _,s,_ in indicators.values() if s=="conservative")
red_count    = sum(1 for _,s,_ in indicators.values() if s=="aggressive")
yellow_count = sum(1 for _,s,_ in indicators.values() if s=="balanced")

if red_count >= 3:
    health_emoji, health_label, health_color, health_msg = "🔴","AGGRESSIVE","#ff4d6d", \
        "Most assumptions exceed live data. Your model may overvalue the stock. Consider adjusting down for a margin of safety."
elif green_count >= 3:
    health_emoji, health_label, health_color, health_msg = "🟢","CONSERVATIVE","#00f5a0", \
        "Most assumptions are below live data. Your model is conservative — a good sign for margin of safety."
else:
    health_emoji, health_label, health_color, health_msg = "🟡","BALANCED","#ffd60a", \
        "Your assumptions are close to live data. This is a reasonable baseline — consider stress-testing with the sensitivity table."

# ── DCF Model ──
st.markdown("---")
st.markdown("## 🚀 DCF Valuation — Step-by-Step")

# ── Assumption Health Score Dashboard ──
st.markdown(f"""
<div style='background:linear-gradient(135deg,rgba(13,59,110,0.5),rgba(5,14,46,0.8));
            border:2px solid {health_color}40;border-radius:14px;padding:18px 24px;margin-bottom:20px;'>
    <div style='font-family:Orbitron,monospace;font-size:0.75rem;color:#8ab4cc;margin-bottom:10px;
                letter-spacing:0.1em;'>📊 ASSUMPTION HEALTH SCORE</div>
    <div style='display:flex;align-items:center;gap:16px;flex-wrap:wrap;'>
        <div style='font-size:2rem;'>{health_emoji}</div>
        <div>
            <div style='font-family:Orbitron,monospace;font-size:1.1rem;font-weight:900;color:{health_color};'>
                {health_label}</div>
            <div style='font-size:0.78rem;color:#caf0f8;margin-top:4px;max-width:500px;'>{health_msg}</div>
        </div>
        <div style='margin-left:auto;display:flex;gap:10px;'>
            <span style='background:rgba(0,245,160,0.15);border:1px solid #00f5a0;border-radius:20px;
                        padding:4px 12px;font-size:0.72rem;color:#00f5a0;font-family:Orbitron,monospace;'>
                🟢 {green_count} Conservative</span>
            <span style='background:rgba(255,214,10,0.15);border:1px solid #ffd60a;border-radius:20px;
                        padding:4px 12px;font-size:0.72rem;color:#ffd60a;font-family:Orbitron,monospace;'>
                🟡 {yellow_count} Balanced</span>
            <span style='background:rgba(255,77,109,0.15);border:1px solid #ff4d6d;border-radius:20px;
                        padding:4px 12px;font-size:0.72rem;color:#ff4d6d;font-family:Orbitron,monospace;'>
                🔴 {red_count} Aggressive</span>
        </div>
    </div>
    <div style='margin-top:12px;font-size:0.68rem;color:#8ab4cc;'>
        <b style='color:#caf0f8;'>Color Key:</b>
        🟢 Conservative = your assumption is below live data (safer, protects against overvaluation) &nbsp;|&nbsp;
        🟡 Balanced = close to live data &nbsp;|&nbsp;
        🔴 Aggressive = above live data (higher risk of overvaluation)
    </div>
</div>
""", unsafe_allow_html=True)

g    = growth_rate_pct      / 100.0
wacc = wacc_pct             / 100.0
tg   = terminal_growth_pct  / 100.0
ebm  = ebit_margin_pct      / 100.0
tax  = tax_rate_pct         / 100.0
rr   = reinvest_rate_pct    / 100.0
n    = int(projection_years)
base_revenue = revenue_ttm if revenue_ttm else 1_000_000_000

with st.expander("📘 STEP 1 · Project Future Revenues", expanded=True):
    st.markdown(f"""
**Step 1 — Revenue Projection**
We grow the base revenue by your assumed growth rate each year.
> **Formula:** `Revenue(t) = Revenue(t-1) × (1 + g)`  where **g = {growth_rate_pct:.1f}%**
    """)
    revenues,ebits,nopats,reinvestments,fcfs,disc_factors,pv_fcfs = ([],[],[],[],[],[],[])
    rev = base_revenue
    for t in range(1, n+1):
        rev      = rev*(1+g)
        ebit     = rev*ebm
        nopat    = ebit*(1-tax)
        reinvest = nopat*rr
        fcf      = nopat-reinvest
        df       = 1/(1+wacc)**t
        pv_fcf   = fcf*df
        revenues.append(rev); ebits.append(ebit); nopats.append(nopat)
        reinvestments.append(reinvest); fcfs.append(fcf)
        disc_factors.append(df); pv_fcfs.append(pv_fcf)

    rev_df = pd.DataFrame({
        "Year":               [f"Year {t}" for t in range(1,n+1)],
        "Revenue ($)":        [f"${v/1e9:.3f}B" for v in revenues],
        "EBIT ($)":           [f"${v/1e9:.3f}B" for v in ebits],
        "NOPAT ($)":          [f"${v/1e9:.3f}B" for v in nopats],
        "Reinvestment ($)":   [f"${v/1e9:.3f}B" for v in reinvestments],
        "Free Cash Flow ($)": [f"${v/1e9:.3f}B" for v in fcfs],
    })
    st.dataframe(rev_df, use_container_width=True, hide_index=True)

    fig_rev = go.Figure()
    fig_rev.add_trace(go.Bar(x=[f"Year {t}" for t in range(1,n+1)],y=[r/1e9 for r in revenues],name="Revenue",marker_color="#00b4d8",opacity=0.8))
    fig_rev.add_trace(go.Bar(x=[f"Year {t}" for t in range(1,n+1)],y=[f/1e9 for f in fcfs],name="Free Cash Flow",marker_color="#ffd60a",opacity=0.9))
    fig_rev.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(5,14,46,0.5)",
        title=dict(text="Projected Revenue vs Free Cash Flow ($B)",font=dict(family="Orbitron",color="#caf0f8")),
        barmode="group",legend=dict(font=dict(color="#caf0f8")),
        xaxis=dict(gridcolor="rgba(0,180,216,0.1)"),yaxis=dict(gridcolor="rgba(0,180,216,0.1)",title="Billions ($)"),height=320)
    st.plotly_chart(fig_rev,use_container_width=True)
    if is_pro:
        st.info("📚 PRO: NOPAT = EBIT × (1 - Tax Rate). FCF = NOPAT - Reinvestment. Fast-growing companies reinvest heavily so FCF may be low even when profits are high.")

with st.expander("📘 STEP 2 · Discount Cash Flows to Present Value", expanded=True):
    st.markdown(f"""
**Step 2 — Discounting**
Future cash flows are worth less today. We discount using WACC = **{wacc_pct:.1f}%**.
> **Formula:** `PV(FCF_t) = FCF_t ÷ (1 + WACC)^t`
    """)
    pv_df = pd.DataFrame({
        "Year":            [f"Year {t}" for t in range(1,n+1)],
        "FCF ($B)":        [f"${v/1e9:.4f}" for v in fcfs],
        "Discount Factor": [f"{df:.6f}" for df in disc_factors],
        "PV of FCF ($B)":  [f"${v/1e9:.4f}" for v in pv_fcfs],
    })
    st.dataframe(pv_df,use_container_width=True,hide_index=True)
    sum_pv_fcf = sum(pv_fcfs)

    fig_pv = go.Figure(go.Waterfall(
        x=[f"Yr {t}" for t in range(1,n+1)],y=[v/1e6 for v in pv_fcfs],
        connector=dict(line=dict(color="rgba(0,180,216,0.3)")),
        increasing=dict(marker_color="#00b4d8"),decreasing=dict(marker_color="#ff4d6d"),
    ))
    fig_pv.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(5,14,46,0.5)",
        title=dict(text="Present Value of Each Year's FCF ($M)",font=dict(family="Orbitron",color="#caf0f8")),
        height=280,xaxis=dict(gridcolor="rgba(0,180,216,0.1)"),yaxis=dict(gridcolor="rgba(0,180,216,0.1)",title="Millions ($)"))
    st.plotly_chart(fig_pv,use_container_width=True)
    st.markdown(f"""
    <div class='stellar-card'>
        <span style='font-family:Orbitron,monospace;font-size:0.7rem;color:#8ab4cc;'>SUM OF PV(FCFs) YEARS 1-{n}</span><br>
        <span style='font-family:Orbitron,monospace;font-size:1.5rem;color:#00b4d8;'>{fmt_billions(sum_pv_fcf)}</span>
    </div>""", unsafe_allow_html=True)

with st.expander("📘 STEP 3 · Calculate Terminal Value", expanded=True):
    st.markdown(f"""
**Step 3 — Terminal Value (Gordon Growth Model)**
Beyond year {n}, the company grows forever at **{terminal_growth_pct:.1f}%** per year.
> **Formula:** `TV = FCF_n × (1 + tg) ÷ (WACC - tg)`
> **Discounted:** `PV(TV) = TV ÷ (1 + WACC)^n`
    """)
    if wacc <= tg:
        st.error("⚠️ WACC must be greater than Terminal Growth Rate! Adjust your inputs.")
        st.stop()

    terminal_value    = fcfs[-1]*(1+tg)/(wacc-tg)
    pv_terminal_value = terminal_value/(1+wacc)**n

    tc1,tc2 = st.columns(2)
    with tc1:
        st.markdown(f"""
        <div class='stellar-card'>
            <div style='font-family:Orbitron,monospace;font-size:0.65rem;color:#8ab4cc;'>TERMINAL VALUE</div>
            <div style='font-family:Orbitron,monospace;font-size:1.6rem;color:#ffd60a;'>{fmt_billions(terminal_value)}</div>
            <div style='font-size:0.72rem;color:#8ab4cc;margin-top:6px;'>= FCF_Y{n} × (1+{terminal_growth_pct}%) ÷ ({wacc_pct}%-{terminal_growth_pct}%)</div>
        </div>""", unsafe_allow_html=True)
    with tc2:
        st.markdown(f"""
        <div class='stellar-card'>
            <div style='font-family:Orbitron,monospace;font-size:0.65rem;color:#8ab4cc;'>PV OF TERMINAL VALUE</div>
            <div style='font-family:Orbitron,monospace;font-size:1.6rem;color:#00f5a0;'>{fmt_billions(pv_terminal_value)}</div>
            <div style='font-size:0.72rem;color:#8ab4cc;margin-top:6px;'>= TV ÷ (1+{wacc_pct}%)^{n}</div>
        </div>""", unsafe_allow_html=True)

    tv_pct = pv_terminal_value/(sum_pv_fcf+pv_terminal_value)*100 if (sum_pv_fcf+pv_terminal_value)!=0 else 0
    st.info(f"📡 Terminal value represents {tv_pct:.1f}% of Enterprise Value. Typically 60-80% for stable companies.")
    if is_pro:
        st.info(f"📚 PRO: Even a 0.5% change in terminal growth can swing valuation 10-20%. It is your most sensitive assumption.")

with st.expander("📘 STEP 4 · Enterprise Value → Equity Value → Per Share", expanded=True):
    st.markdown("""
**Step 4 — Bridge to Intrinsic Value**
> `Enterprise Value = Σ PV(FCFs) + PV(Terminal Value)`
> `Equity Value = Enterprise Value − Total Debt + Cash`
> `Intrinsic Value / Share = Equity Value ÷ Shares Outstanding`
    """)
    enterprise_value = sum_pv_fcf+pv_terminal_value
    equity_value     = enterprise_value-total_debt+total_cash
    value_per_share  = equity_value/shares_out if shares_out and shares_out>0 else None

    sc1,sc2,sc3,sc4 = st.columns(4)
    with sc1: st.metric("Sum PV(FCFs)",    fmt_billions(sum_pv_fcf))
    with sc2: st.metric("+ PV(Terminal)",  fmt_billions(pv_terminal_value))
    with sc3: st.metric("Enterprise Value",fmt_billions(enterprise_value))
    with sc4: st.metric("Equity Value",    fmt_billions(equity_value))

    st.markdown(f"""
    <div class='stellar-card' style='margin-top:14px;'>
        <div style='font-family:Orbitron,monospace;font-size:0.7rem;color:#00b4d8;margin-bottom:10px;'>BRIDGE: ENTERPRISE → EQUITY VALUE</div>
        <table style='width:100%;font-size:0.82rem;border-collapse:collapse;'>
            <tr><td style='color:#caf0f8;padding:5px 0;'>Enterprise Value</td><td style='text-align:right;color:#00b4d8;font-family:Orbitron,monospace;'>{fmt_billions(enterprise_value)}</td></tr>
            <tr><td style='color:#ff4d6d;padding:5px 0;'>− Total Debt<br><span style='font-size:0.68rem;color:#8ab4cc;font-family:Exo 2,sans-serif;'>Exact: ${total_debt:,.0f}</span></td><td style='text-align:right;color:#ff4d6d;font-family:Orbitron,monospace;'>({fmt_billions(total_debt)})</td></tr>
            <tr><td style='color:#00f5a0;padding:5px 0;'>+ Cash &amp; Equivalents<br><span style='font-size:0.68rem;color:#8ab4cc;font-family:Exo 2,sans-serif;'>Exact: ${total_cash:,.0f}</span></td><td style='text-align:right;color:#00f5a0;font-family:Orbitron,monospace;'>{fmt_billions(total_cash)}</td></tr>
            <tr style='border-top:1px solid rgba(0,180,216,0.3);'>
                <td style='color:#ffd60a;padding:8px 0;font-weight:700;'>= Equity Value</td>
                <td style='text-align:right;color:#ffd60a;font-family:Orbitron,monospace;font-weight:700;'>{fmt_billions(equity_value)}</td></tr>
        </table>
    </div>""", unsafe_allow_html=True)

# ── Verdict ──
st.markdown("---")
st.markdown("## 🌟 Valuation Verdict")

if value_per_share is not None and current_price and current_price > 0:
    updown_pct     = (value_per_share-current_price)/current_price*100
    is_undervalued = value_per_share > current_price
    verdict_class  = "stellar-card-green" if is_undervalued else "stellar-card-red"
    verdict_color  = "#00f5a0" if is_undervalued else "#ff4d6d"
    verdict_icon   = "UNDERVALUED" if is_undervalued else "OVERVALUED"
    verdict_msg    = (f"Stock appears {abs(updown_pct):.1f}% undervalued — potential upside if assumptions hold."
                      if is_undervalued else
                      f"Stock appears {abs(updown_pct):.1f}% overvalued — market may be pricing in higher growth.")

    vc1,vc2,vc3 = st.columns(3)
    with vc1:
        st.markdown(f"""
        <div class='{verdict_class}' style='text-align:center;'>
            <div style='font-family:Orbitron,monospace;font-size:0.65rem;color:#8ab4cc;'>DCF INTRINSIC VALUE</div>
            <div style='font-family:Orbitron,monospace;font-size:2.5rem;font-weight:900;color:{verdict_color};margin:8px 0;'>${value_per_share:,.2f}</div>
            <div style='font-size:0.7rem;color:#8ab4cc;'>per share (your model)</div>
        </div>""", unsafe_allow_html=True)
    with vc2:
        st.markdown(f"""
        <div class='stellar-card-gold' style='text-align:center;'>
            <div style='font-family:Orbitron,monospace;font-size:0.65rem;color:#8ab4cc;'>CURRENT MARKET PRICE</div>
            <div style='font-family:Orbitron,monospace;font-size:2.5rem;font-weight:900;color:#ffd60a;margin:8px 0;'>${current_price:,.2f}</div>
            <div style='font-size:0.7rem;color:#8ab4cc;'>per share (live market)</div>
        </div>""", unsafe_allow_html=True)
    with vc3:
        st.markdown(f"""
        <div class='{verdict_class}' style='text-align:center;'>
            <div style='font-family:Orbitron,monospace;font-size:0.65rem;color:#8ab4cc;margin-bottom:8px;'>VERDICT</div>
            <div style='font-family:Orbitron,monospace;font-size:1.1rem;font-weight:900;color:{verdict_color};'>{verdict_icon}</div>
            <div style='font-family:Orbitron,monospace;font-size:1.8rem;font-weight:900;color:{verdict_color};margin:6px 0;'>{updown_pct:+.1f}%</div>
            <div style='font-size:0.7rem;color:#8ab4cc;'>{verdict_msg}</div>
        </div>""", unsafe_allow_html=True)

    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value_per_share,
        delta={"reference":current_price,"valueformat":".2f","prefix":"$"},
        number={"prefix":"$","valueformat":".2f","font":{"family":"Orbitron","color":verdict_color}},
        title={"text":"Intrinsic Value vs Market Price","font":{"family":"Orbitron","color":"#caf0f8"}},
        gauge={
            "axis":{"range":[0,max(value_per_share,current_price)*1.4],"tickcolor":"#8ab4cc","tickwidth":1},
            "bar":{"color":verdict_color,"thickness":0.3},
            "bgcolor":"rgba(5,14,46,0.8)","bordercolor":"rgba(0,180,216,0.3)",
            "steps":[
                {"range":[0,current_price*0.8],"color":"rgba(255,77,109,0.15)"},
                {"range":[current_price*0.8,current_price*1.2],"color":"rgba(255,214,10,0.15)"},
                {"range":[current_price*1.2,max(value_per_share,current_price)*1.4],"color":"rgba(0,245,160,0.1)"},
            ],
            "threshold":{"line":{"color":"#ffd60a","width":3},"value":current_price},
        }
    ))
    fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)",font_color="#caf0f8",height=300,margin=dict(l=40,r=40,t=60,b=20))
    st.plotly_chart(fig_gauge,use_container_width=True)

    compare_fig = go.Figure()
    compare_fig.add_trace(go.Bar(
        x=["Market Price","DCF Intrinsic Value"]+(["Analyst Target"] if analyst_target else []),
        y=[current_price,value_per_share]+([analyst_target] if analyst_target else []),
        marker_color=["#ffd60a",verdict_color]+(["#00b4d8"] if analyst_target else []),
        text=[f"${current_price:,.2f}",f"${value_per_share:,.2f}"]+([f"${analyst_target:,.2f}"] if analyst_target else []),
        textposition="outside",textfont=dict(family="Orbitron",color="#caf0f8",size=11),
    ))
    compare_fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(5,14,46,0.5)",
        title=dict(text="Price Comparison",font=dict(family="Orbitron",color="#caf0f8")),
        height=320,xaxis=dict(gridcolor="rgba(0,180,216,0.1)"),
        yaxis=dict(gridcolor="rgba(0,180,216,0.1)",title="Price ($)"),showlegend=False)
    st.plotly_chart(compare_fig,use_container_width=True)
else:
    st.warning("Unable to calculate per-share value — shares outstanding data unavailable.")

# ── Sensitivity (PRO) ──
if is_pro and run_sensitivity and value_per_share is not None:
    st.markdown("---")
    st.markdown("## 🛸 PRO: Sensitivity Analysis")
    st.markdown("Intrinsic value per share across different WACC and Revenue Growth combinations.")
    wacc_range   = np.arange(max(wacc-0.04,0.01), wacc+0.05, 0.01)
    growth_range = np.arange(g-0.04, g+0.05, 0.01)
    sens_data = {}
    for w in wacc_range:
        row = {}
        for gr in growth_range:
            if w <= tg:
                row[f"{gr*100:.0f}%"] = "N/A"; continue
            f_list,pv_list = [],[]
            rev_s = base_revenue
            for t in range(1,n+1):
                rev_s = rev_s*(1+gr)
                fcf_s = rev_s*ebm*(1-tax)*(1-rr)
                pv_s  = fcf_s/(1+w)**t
                f_list.append(fcf_s); pv_list.append(pv_s)
            tv_s  = f_list[-1]*(1+tg)/(w-tg)
            ptv_s = tv_s/(1+w)**n
            eq_s  = sum(pv_list)+ptv_s-total_debt+total_cash
            vps_s = eq_s/shares_out if shares_out else None
            row[f"{gr*100:.0f}%"] = f"${vps_s:,.0f}" if vps_s else "N/A"
        sens_data[f"WACC {w*100:.0f}%"] = row
    sens_df = pd.DataFrame(sens_data).T
    sens_df.index.name = "WACC vs Growth"
    st.dataframe(sens_df,use_container_width=True)
    st.info(f"Your inputs: WACC={wacc_pct:.0f}%, Growth={growth_rate_pct:.0f}%. As WACC↑ → value↓. As Growth↑ → value↑.")

# ── Full Projection Summary ──
st.markdown("---")
st.markdown("## 📋 Full Projection Summary")
summary_df = pd.DataFrame({
    "Year":            [f"Year {t}" for t in range(1,n+1)],
    "Revenue":         [f"${v:,.0f}" for v in revenues],
    "EBIT":            [f"${v:,.0f}" for v in ebits],
    "NOPAT":           [f"${v:,.0f}" for v in nopats],
    "Reinvestment":    [f"${v:,.0f}" for v in reinvestments],
    "Free Cash Flow":  [f"${v:,.0f}" for v in fcfs],
    "Discount Factor": [f"{df:.6f}"  for df in disc_factors],
    "PV of FCF":       [f"${v:,.0f}" for v in pv_fcfs],
})
term_row = {
    "Year":f"Terminal (Yr {n}+)","Revenue":"—","EBIT":"—","NOPAT":"—","Reinvestment":"—",
    "Free Cash Flow":f"${terminal_value:,.0f}",
    "Discount Factor":f"1/(1+{wacc_pct:.1f}%)^{n}",
    "PV of FCF":f"${pv_terminal_value:,.0f}",
}
summary_df = pd.concat([summary_df,pd.DataFrame([term_row])],ignore_index=True)
st.dataframe(summary_df,use_container_width=True,hide_index=True)

if value_per_share is not None and current_price and current_price > 0:
    st.markdown(f"""
    <div class='stellar-card-gold' style='margin-top:14px;'>
        <div style='font-family:Orbitron,monospace;font-size:0.8rem;color:#ffd60a;margin-bottom:12px;'>VALUATION SUMMARY</div>
        <table style='width:100%;font-size:0.85rem;border-collapse:collapse;color:#caf0f8;'>
            <tr><td>Sum of PV(FCFs) Yr 1-{n}</td><td style='text-align:right;font-family:Orbitron,monospace;color:#00b4d8;'>{fmt_billions(sum_pv_fcf)}</td></tr>
            <tr><td>PV of Terminal Value</td><td style='text-align:right;font-family:Orbitron,monospace;color:#00b4d8;'>{fmt_billions(pv_terminal_value)}</td></tr>
            <tr style='border-top:1px solid rgba(0,180,216,0.2);'>
                <td style='padding-top:8px;font-weight:700;'>Enterprise Value</td>
                <td style='text-align:right;font-family:Orbitron,monospace;color:#ffd60a;padding-top:8px;'>{fmt_billions(enterprise_value)}</td></tr>
            <tr><td style='color:#ff4d6d;'>− Total Debt<br><span style='font-size:0.68rem;color:#8ab4cc;'>Exact: ${total_debt:,.0f}</span></td><td style='text-align:right;font-family:Orbitron,monospace;color:#ff4d6d;'>({fmt_billions(total_debt)})</td></tr>
            <tr><td style='color:#00f5a0;'>+ Cash &amp; Equivalents<br><span style='font-size:0.68rem;color:#8ab4cc;'>Exact: ${total_cash:,.0f}</span></td><td style='text-align:right;font-family:Orbitron,monospace;color:#00f5a0;'>{fmt_billions(total_cash)}</td></tr>
            <tr style='border-top:1px solid rgba(255,214,10,0.3);'>
                <td style='padding-top:8px;font-weight:700;'>Equity Value</td>
                <td style='text-align:right;font-family:Orbitron,monospace;color:#ffd60a;padding-top:8px;'>{fmt_billions(equity_value)}</td></tr>
            <tr><td style='color:#8ab4cc;'>Shares Outstanding</td>
                <td style='text-align:right;font-family:Orbitron,monospace;color:#8ab4cc;'>{fmt_billions(shares_out).replace("$","") if shares_out else "N/A"}</td></tr>
            <tr style='border-top:1px solid rgba(255,214,10,0.5);'>
                <td style='padding-top:10px;font-size:1rem;font-weight:900;font-family:Orbitron,monospace;color:#ffd60a;'>INTRINSIC VALUE PER SHARE</td>
                <td style='text-align:right;font-family:Orbitron,monospace;color:#00f5a0;font-size:1.2rem;font-weight:900;padding-top:10px;'>
                    {"$"+f"{value_per_share:,.2f}" if value_per_share else "N/A"}</td></tr>
            <tr><td style='color:#8ab4cc;font-size:0.75rem;'>Current Market Price</td>
                <td style='text-align:right;font-family:Orbitron,monospace;color:#ffd60a;font-size:0.75rem;'>${current_price:,.2f}</td></tr>
        </table>
    </div>""", unsafe_allow_html=True)

# ── Assumption Report Card ──
st.markdown("---")
st.markdown("## 🎓 Assumption Report Card")
st.markdown("*How do your assumptions stack up against live market data? This section grades each input.*")

report_items = [
    ("📈 Revenue Growth Rate", growth_rate_pct, ld_ref.get("growth_rate_pct"), True,
     "Revenue growth drives the top line of your entire model. Higher growth = higher intrinsic value. Compare to analyst estimates on Yahoo Finance > Analysis tab."),
    ("💰 WACC", wacc_pct, ld_ref.get("wacc_pct"), False,
     "WACC is your discount rate — the higher it is, the less future cash flows are worth today. A lower WACC assumption inflates valuation. Use CAPM as your anchor."),
    ("🏭 EBIT Margin", ebit_margin_pct, ld_ref.get("ebit_margin_pct"), True,
     "Operating margin shows how profitable the company's core business is. Assuming margins higher than historical levels is aggressive unless there's a clear reason."),
    ("🌍 Terminal Growth Rate", terminal_growth_pct, ld_ref.get("terminal_growth_pct"), True,
     "This is the most sensitive assumption in your model. Should never exceed long-run GDP growth (~2.5%). Even small changes here swing valuation dramatically."),
]

for label, user_val, live_val, higher_aggressive, explanation in report_items:
    emoji, status, status_msg = get_indicator(user_val, live_val, higher_aggressive)
    color = {"conservative":"#00f5a0","aggressive":"#ff4d6d","balanced":"#ffd60a","neutral":"#8ab4cc"}[status]
    live_display = f"{live_val:.1f}%" if live_val is not None else "N/A"

    st.markdown(f"""
    <div style='background:linear-gradient(135deg,rgba(13,59,110,0.3),rgba(5,14,46,0.6));
                border-left:4px solid {color};border-radius:10px;padding:14px 18px;margin:8px 0;'>
        <div style='display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;'>
            <div>
                <span style='font-family:Orbitron,monospace;font-size:0.8rem;color:#caf0f8;font-weight:700;'>{label}</span>
                <span style='background:rgba(0,0,0,0.3);border:1px solid {color}40;border-radius:12px;
                            padding:2px 10px;font-size:0.7rem;color:{color};font-family:Orbitron,monospace;margin-left:10px;'>
                    {emoji} {status.upper()}</span>
            </div>
            <div style='display:flex;gap:20px;font-size:0.8rem;'>
                <span style='color:#8ab4cc;'>Your Value: <b style='color:#ffd60a;'>{user_val:.1f}%</b></span>
                <span style='color:#8ab4cc;'>Live Data: <b style='color:#caf0f8;'>{live_display}</b></span>
            </div>
        </div>
        <div style='font-size:0.75rem;color:#8ab4cc;margin-top:8px;line-height:1.5;'>{status_msg}. {explanation}</div>
    </div>""", unsafe_allow_html=True)

overall_score = max(0, 100 - red_count*25 + green_count*10)
score_color = "#00f5a0" if overall_score >= 70 else ("#ffd60a" if overall_score >= 45 else "#ff4d6d")
st.markdown(f"""
<div style='background:linear-gradient(135deg,rgba(13,59,110,0.5),rgba(5,14,46,0.8));
            border:2px solid {score_color}60;border-radius:14px;padding:20px 24px;margin-top:16px;text-align:center;'>
    <div style='font-family:Orbitron,monospace;font-size:0.75rem;color:#8ab4cc;letter-spacing:0.1em;margin-bottom:8px;'>
        OVERALL ASSUMPTION CONFIDENCE SCORE</div>
    <div style='font-family:Orbitron,monospace;font-size:3rem;font-weight:900;color:{score_color};'>{overall_score}/100</div>
    <div style='font-size:0.8rem;color:#caf0f8;margin-top:8px;'>
        {"🟢 Strong margin of safety — conservative assumptions protect against overvaluation." if overall_score>=70 else
         "🟡 Balanced model — reasonable assumptions with some areas to watch." if overall_score>=45 else
         "🔴 Aggressive assumptions — your model may overvalue the stock. Consider applying a discount."}
    </div>
</div>""", unsafe_allow_html=True)

# ── Learning Center ──
st.markdown("---")
st.markdown("## 📚 Learning Center")

with st.expander("📖 Full Glossary — Key Financial Terms"):
    st.markdown("""
| Term | Definition |
|------|-----------|
| **DCF** | Discounted Cash Flow — values a company based on PV of future free cash flows |
| **WACC** | Weighted Average Cost of Capital — blended required return for all investors |
| **CAPM** | Capital Asset Pricing Model — Ke = Rf + β × MRP |
| **Beta (β)** | Volatility of a stock relative to the market. β>1 = more volatile |
| **EBIT** | Earnings Before Interest and Tax — operating profit |
| **NOPAT** | Net Operating Profit After Tax = EBIT × (1 - Tax Rate) |
| **FCF** | Free Cash Flow = NOPAT - Reinvestment |
| **Terminal Value** | Value of all cash flows beyond the projection period |
| **Intrinsic Value** | True economic value of a stock, independent of current market price |
| **Enterprise Value** | Total value of the firm (equity + debt - cash) |
| **Equity Value** | Value attributable to shareholders = EV - Debt + Cash |
| **Margin of Safety** | Buffer between intrinsic value and market price |
| **Conservative** | Assumption below live data — safer, protects against overvaluation |
| **Aggressive** | Assumption above live data — higher risk of overvaluing the stock |
    """)

with st.expander("🎓 How to Use This App — Student Guide"):
    st.markdown("""
**1. Enter a Ticker or Company Name** — Type AAPL, MSFT, Apple, Microsoft, etc. Hit Refresh.

**2. Auto-Populated Defaults** — When you load a ticker, assumptions auto-fill with live data (operating margin, beta-based WACC, revenue growth).

**3. Lock Your Values** — Check the 🔒 Lock box to keep your assumptions when switching tickers. Live data notes appear next to each slider.

**4. Easy vs Pro Mode** — Easy: sliders only. Pro: type values directly OR use sliders — both are masters and both affect the calculations.

**5. Reset Button** — Resets to the current ticker's live defaults. If locked, it will ask you to confirm first.

**6. Assumption Health Score** — Dashboard above the DCF shows if your model is Conservative, Balanced, or Aggressive.

**7. Report Card** — Bottom section grades each assumption individually with explanations.

**Finding Good Inputs:**
- Yahoo Finance > Analysis tab for analyst growth estimates
- WACC via CAPM: Rf + β × MRP (Rf≈4.5%, MRP≈5.5%)
- Margin of Safety: Benjamin Graham suggests 30%+ discount before buying
    """)

with st.expander("⚖️ Limitations of DCF Models"):
    st.markdown("""
1. **Garbage In, Garbage Out** — Small errors in assumptions compound over time
2. **Terminal Value Dominance** — Often 60-80% of value comes from terminal value
3. **No Qualitative Factors** — Brand strength, management quality, competitive moat not captured
4. **Static Assumptions** — Real companies don't grow at a constant rate forever
5. **Best Practice** — Always use DCF alongside comparable company multiples analysis
    """)

st.markdown("---")
st.markdown("""
<div style='text-align:center;padding:20px 0 30px;font-family:Exo 2,sans-serif;color:#8ab4cc;'>
    <div style='font-family:Orbitron,monospace;font-size:0.8rem;color:#00b4d8;margin-bottom:8px;'>🚀 STELLAR VALUATION ENGINE</div>
    <div style='font-size:0.72rem;'>FINA 4011/5011 · Group Project 2 · Marquette University<br>Data via Yahoo Finance · Refreshed live</div>
    <div style='font-size:0.65rem;color:#567;margin-top:8px;'>For educational purposes only. Not financial advice.</div>
</div>""", unsafe_allow_html=True)
