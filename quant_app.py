"""
╔══════════════════════════════════════════════════════════════╗
║   MEAN REVERSION RESEARCH ENGINE  —  NSE EQUITIES  v3.0    ║
║   Run:  streamlit run quant_app.py                          ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
from matplotlib.lines import Line2D
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(page_title="Mean Reversion Engine", page_icon="◈", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Mono:ital,wght@0,300;0,400;0,500;1,300&family=DM+Sans:wght@300;400;500;600&display=swap');

  /* ── BASE ── */
  html, body, [class*="css"], .stApp {
    background-color:#000!important;
    color:#d0d0d0!important;
    font-family:'DM Sans',sans-serif!important;
  }

  /* ── SIDEBAR ── */
  section[data-testid="stSidebar"] {
    background-color:#050505!important;
    border-right:1px solid #1a1a1a!important;
  }
  section[data-testid="stSidebar"] * { color:#d0d0d0!important; }
  section[data-testid="stSidebar"] label {
    font-family:'DM Mono',monospace!important;
    font-size:10px!important;
    letter-spacing:2px!important;
    color:#bbb!important;
    text-transform:uppercase!important;
  }
  section[data-testid="stSidebar"] p {
    color:#bbb!important;
    font-size:12px!important;
  }

  /* ── TEXT INPUT (Ticker box) ── */
  div[data-testid="stTextInput"] input {
    background:#0d0d0d!important;
    border:1px solid #2a2a2a!important;
    border-radius:4px!important;
    color:#f0f0f0!important;
    font-family:'DM Mono',monospace!important;
    font-size:13px!important;
    letter-spacing:1.5px!important;
    padding:10px 14px!important;
    caret-color:#00ffcc!important;
  }
  div[data-testid="stTextInput"] input:focus {
    border-color:#00ffcc44!important;
    outline:none!important;
    box-shadow:0 0 0 1px #00ffcc22!important;
  }
  div[data-testid="stTextInput"] input::placeholder {
    color:#444!important;
  }
  div[data-testid="stTextInput"] label {
    font-family:'DM Mono',monospace!important;
    font-size:10px!important;
    letter-spacing:2px!important;
    color:#bbb!important;
    text-transform:uppercase!important;
  }

  /* ── NUMBER INPUT ── */
  div[data-testid="stNumberInput"] input {
    background:#0d0d0d!important;
    border:1px solid #2a2a2a!important;
    border-radius:4px!important;
    color:#f0f0f0!important;
    font-family:'DM Mono',monospace!important;
    font-size:13px!important;
  }
  div[data-testid="stNumberInput"] input:focus {
    border-color:#00ffcc44!important;
    box-shadow:0 0 0 1px #00ffcc22!important;
  }

  /* ── SELECT BOX ── */
  div[data-testid="stSelectbox"] > div > div {
    background:#0d0d0d!important;
    border:1px solid #2a2a2a!important;
    border-radius:4px!important;
    color:#f0f0f0!important;
    font-family:'DM Mono',monospace!important;
    font-size:12px!important;
  }
  div[data-testid="stSelectbox"] svg { fill:#888!important; }

  /* ── RADIO ── */
  div[data-testid="stRadio"] label span { color:#d0d0d0!important; font-size:12px!important; }

  /* ── METRICS ── */
  div[data-testid="metric-container"] {
    background:#080808!important;
    border:1px solid #1e1e1e!important;
    border-radius:4px!important;
    padding:16px 20px!important;
  }
  div[data-testid="metric-container"] label {
    color:#888!important;
    font-size:9px!important;
    letter-spacing:2.5px!important;
    font-family:'DM Mono',monospace!important;
    text-transform:uppercase!important;
  }
  div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    font-size:26px!important;
    font-weight:500!important;
    font-family:'DM Mono',monospace!important;
    letter-spacing:-1px!important;
    color:#f0f0f0!important;
  }
  div[data-testid="metric-container"] div[data-testid="stMetricDelta"] {
    font-size:10px!important;
    font-family:'DM Mono',monospace!important;
  }

  /* ── TABS ── */
  button[data-baseweb="tab"] {
    background:transparent!important;
    color:#888!important;
    border:none!important;
    border-bottom:1px solid #1e1e1e!important;
    border-radius:0!important;
    font-family:'DM Mono',monospace!important;
    font-size:10px!important;
    letter-spacing:2px!important;
    text-transform:uppercase!important;
    padding:12px 24px!important;
    transition:color 0.2s!important;
  }
  button[data-baseweb="tab"]:hover { color:#ccc!important; }
  button[data-baseweb="tab"][aria-selected="true"] {
    background:transparent!important;
    color:#f0f0f0!important;
    border-bottom:1px solid #00ffcc!important;
  }

  /* ── DATAFRAME ── */
  .stDataFrame th {
    background:#080808!important;
    font-family:'DM Mono',monospace!important;
    font-size:9px!important;
    letter-spacing:2px!important;
    color:#aaa!important;
    text-transform:uppercase!important;
    padding:10px 14px!important;
  }
  .stDataFrame td {
    font-family:'DM Mono',monospace!important;
    font-size:11px!important;
    color:#ccc!important;
    padding:8px 14px!important;
  }

  /* ── HEADERS ── */
  h1 {
    font-family:'DM Mono',monospace!important;
    font-size:18px!important;
    font-weight:400!important;
    letter-spacing:4px!important;
    color:#f0f0f0!important;
    text-transform:uppercase!important;
  }

  /* ── EXPANDERS ── */
  details {
    background:#080808!important;
    border:1px solid #1e1e1e!important;
    border-radius:6px!important;
    margin-bottom:8px!important;
  }
  details summary {
    font-family:'DM Mono',monospace!important;
    font-size:10px!important;
    letter-spacing:2px!important;
    color:#aaa!important;
    text-transform:uppercase!important;
    padding:14px 18px!important;
    cursor:pointer!important;
    transition:color 0.2s!important;
  }
  details summary:hover { color:#f0f0f0!important; }
  details[open] summary {
    color:#f0f0f0!important;
    border-bottom:1px solid #1e1e1e!important;
    padding-bottom:14px!important;
  }

  /* ── DIVIDER ── */
  hr { border-color:#181818!important; margin:18px 0!important; }

  /* ── SLIDERS ── */
  .stSlider > div > div > div { background:#d0d0d0!important; }
  .stSlider > div > div > div > div { background:#00ffcc!important; }
  div[data-testid="stSlider"] p { color:#bbb!important; font-size:11px!important; }

  /* ── RUN BUTTON ── */
  .stButton > button {
    background:#000!important;
    border:1px solid #2a2a2a!important;
    color:#d0d0d0!important;
    font-family:'DM Mono',monospace!important;
    letter-spacing:3px!important;
    font-size:10px!important;
    border-radius:3px!important;
    text-transform:uppercase!important;
    padding:12px 0!important;
    transition:all 0.2s!important;
  }
  .stButton > button:hover {
    background:#050505!important;
    border-color:#00ffcc55!important;
    color:#f0f0f0!important;
  }

  /* ── PROGRESS BAR ── */
  .stProgress > div > div { background:#00ffcc!important; }
  .stProgress > div { background:#111!important; }

  /* ── ALERTS ── */
  .stInfo, .stWarning, .stError {
    font-family:'DM Mono',monospace!important;
    font-size:11px!important;
    letter-spacing:0.5px!important;
  }

  /* ── HIDE CHROME ── */
  #MainMenu, footer, header { visibility:hidden; }
  .block-container { padding-top:28px!important; padding-bottom:40px!important; }

  /* ── EXPLANATION CARDS ── */
  .excard {
    background:#070707;
    border:1px solid #1e1e1e;
    border-left:2px solid #2a2a2a;
    border-radius:6px;
    padding:16px 20px;
    margin:6px 0;
    font-family:'DM Sans',sans-serif;
    font-size:12px;
    line-height:1.8;
    color:#bbb;
  }
  .excard strong { color:#f0f0f0; font-weight:500; }
  .excard .lbl {
    font-family:'DM Mono',monospace;
    font-size:9px;
    letter-spacing:2.5px;
    color:#888;
    text-transform:uppercase;
    margin-bottom:10px;
    display:block;
  }

  /* ── SECTION LABELS ── */
  .seclabel {
    font-family:'DM Mono',monospace;
    font-size:9px;
    letter-spacing:3px;
    color:#888;
    text-transform:uppercase;
    margin:24px 0 12px 0;
    padding-bottom:10px;
    border-bottom:1px solid #181818;
  }

  /* ── SCROLLBAR ── */
  ::-webkit-scrollbar { width:4px; height:4px; }
  ::-webkit-scrollbar-track { background:#000; }
  ::-webkit-scrollbar-thumb { background:#222; border-radius:2px; }
  ::-webkit-scrollbar-thumb:hover { background:#333; }
</style>
""", unsafe_allow_html=True)

# ── COLORS ─────────────────────────────────────────────────────────────────────
BLACK="000000"; SURFACE="#050505"; CARD="#080808"; BORDER="#141414"; DIM="#1a1a1a"
CYAN="#00ffcc"; AMBER="#ffb300"; RED="#ff4455"; GREEN="#00e676"
WHITE="#f0f0f0"; GREY="#333"; MID="#888"; LIGHT="#aaa"

plt.rcParams.update({
    "figure.facecolor":"#000000","axes.facecolor":"#000000","axes.edgecolor":"#141414",
    "axes.labelcolor":"#999","axes.titlecolor":"#e8e8e8","axes.titlepad":14,
    "axes.spines.top":False,"axes.spines.right":False,"axes.labelsize":8,"axes.titlesize":9,
    "grid.color":"#080808","grid.linewidth":0.8,"text.color":"#e8e8e8",
    "xtick.color":"#777","ytick.color":"#777","xtick.labelsize":7,"ytick.labelsize":7,
    "legend.facecolor":"#050505","legend.edgecolor":"#141414","legend.fontsize":7.5,
    "figure.dpi":140,"font.family":"monospace","lines.antialiased":True,
})

NIFTY50 = [
    "RELIANCE.NS","TCS.NS","HDFCBANK.NS","INFY.NS","ICICIBANK.NS","HINDUNILVR.NS",
    "ITC.NS","SBIN.NS","BHARTIARTL.NS","KOTAKBANK.NS","LT.NS","AXISBANK.NS",
    "ASIANPAINT.NS","MARUTI.NS","SUNPHARMA.NS","TITAN.NS","NESTLEIND.NS","BAJFINANCE.NS",
    "WIPRO.NS","ULTRACEMCO.NS","TECHM.NS","POWERGRID.NS","NTPC.NS","HCLTECH.NS","ONGC.NS",
    "JSWSTEEL.NS","TATASTEEL.NS","ADANIPORTS.NS","BAJAJFINSV.NS","DIVISLAB.NS",
    "DRREDDY.NS","EICHERMOT.NS","GRASIM.NS","HEROMOTOCO.NS","HINDALCO.NS",
    "M&M.NS","CIPLA.NS","COALINDIA.NS","BPCL.NS",
]

# ── FUNCTIONS ──────────────────────────────────────────────────────────────────
@st.cache_data(ttl=300, show_spinner=False)
def fetch_stock(ticker, period):
    df = yf.download(ticker, period=period, interval="1d", progress=False, auto_adjust=True)
    if df.empty: return None
    df = df[["Open","High","Low","Close","Volume"]].copy()
    df.columns = ["Open","High","Low","Close","Volume"]
    df.dropna(inplace=True); df.index = pd.to_datetime(df.index)
    return df

def add_signals(df, window, entry_z, exit_z, trend_thr):
    df = df.copy()
    df["mean"] = df["Close"].rolling(window).mean()
    df["std"]  = df["Close"].rolling(window).std()
    df["upper"] = df["mean"] + entry_z * df["std"]
    df["lower"] = df["mean"] - entry_z * df["std"]
    df["upper_1sd"] = df["mean"] + 1.0 * df["std"]
    df["lower_1sd"] = df["mean"] - 1.0 * df["std"]
    df["z"] = (df["Close"] - df["mean"]) / df["std"]
    delta = df["Close"].diff()
    gain  = delta.clip(lower=0).rolling(14).mean()
    loss  = (-delta.clip(upper=0)).rolling(14).mean()
    df["rsi"] = 100 - (100 / (1 + gain / loss.replace(0, np.nan)))
    hl,hc,lc = df["High"]-df["Low"],(df["High"]-df["Close"].shift()).abs(),(df["Low"]-df["Close"].shift()).abs()
    df["atr"] = pd.concat([hl,hc,lc],axis=1).max(axis=1).rolling(14).mean()
    df["ma50"] = df["Close"].rolling(50).mean()
    df["trend_slope"] = df["ma50"].diff(5) / df["ma50"].shift(5) * 100
    strong_trend = df["trend_slope"].abs() > trend_thr
    df["signal"] = 0
    df.loc[df["z"] < -entry_z, "signal"] =  1
    df.loc[df["z"] >  entry_z, "signal"] = -1
    df.loc[strong_trend, "signal"] = 0
    return df.dropna()

def run_backtest(df, exit_z, capital):
    cash, position, entry_price = capital, 0, 0
    trades, equity_curve = [], []

    for i in range(len(df)):
        row        = df.iloc[i]
        price      = float(row["Close"])
        sig        = int(row["signal"])
        z          = float(row["z"])

        # EXIT LONG
        if position > 0 and z >= -exit_z:
            pnl   = (price - entry_price) * position
            cash  += position * price
            trades.append({
                "Type":"LONG","Entry ₹":round(entry_price,2),"Exit ₹":round(price,2),
                "Shares":position,"P&L ₹":round(pnl,2),
                "Return %":round((price/entry_price - 1)*100, 3),
                "Exit Date":df.index[i].date()
            })
            position = 0

        # EXIT SHORT
        elif position < 0 and z <= exit_z:
            shares = abs(position)
            pnl    = (entry_price - price) * shares
            cash  += shares * entry_price + pnl
            trades.append({
                "Type":"SHORT","Entry ₹":round(entry_price,2),"Exit ₹":round(price,2),
                "Shares":shares,"P&L ₹":round(pnl,2),
                "Return %":round((entry_price/price - 1)*100, 3),
                "Exit Date":df.index[i].date()
            })
            position = 0

        # ENTER TRADE
        if position == 0 and sig != 0:
            shares = int(cash * 0.95 / price)
            if shares > 0:
                if sig == 1:
                    cash        -= shares * price
                    position     = shares
                    entry_price  = price
                elif sig == -1:
                    cash        -= shares * price
                    position     = -shares
                    entry_price  = price

        # MARK TO MARKET
        if position > 0:
            mtm = cash + position * price
        elif position < 0:
            s = abs(position)
            mtm = cash + s * entry_price + (entry_price - price) * s
        else:
            mtm = cash

        equity_curve.append({"date": df.index[i], "equity": round(mtm, 2)})

    return pd.DataFrame(trades), pd.DataFrame(equity_curve).set_index("date")

def compute_metrics(tdf, edf, capital):
    if tdf.empty: return {}
    eq = edf["equity"]; total_ret = (eq.iloc[-1]/capital-1)*100
    daily_ret = eq.pct_change().dropna()
    ann_ret = daily_ret.mean()*252*100; ann_vol = daily_ret.std()*np.sqrt(252)*100
    roll_max = eq.cummax(); dd = (eq-roll_max)/roll_max*100; max_dd = dd.min()
    rf = 6.5/252/100; sharpe = ((daily_ret-rf).mean()/daily_ret.std())*np.sqrt(252)
    downside = daily_ret[daily_ret<0].std()
    sortino = (daily_ret.mean()/downside)*np.sqrt(252) if downside>0 else np.inf
    calmar = ann_ret/abs(max_dd) if max_dd!=0 else np.inf
    winners = tdf[tdf["P&L ₹"]>0]; losers = tdf[tdf["P&L ₹"]<=0]
    win_rate = len(winners)/len(tdf)*100
    pf = abs(winners["P&L ₹"].sum()/losers["P&L ₹"].sum()) if len(losers)>0 else np.inf
    return dict(total_ret=total_ret,ann_ret=ann_ret,ann_vol=ann_vol,max_dd=max_dd,
                sharpe=sharpe,sortino=sortino,calmar=calmar,win_rate=win_rate,profit_factor=pf,
                avg_win=winners["P&L ₹"].mean() if len(winners) else 0,
                avg_loss=losers["P&L ₹"].mean() if len(losers) else 0,
                best=tdf["P&L ₹"].max(),worst=tdf["P&L ₹"].min(),n_trades=len(tdf),drawdown=dd,eq=eq)

def excard(label, content):
    st.markdown(f'<div class="excard"><span class="lbl">{label}</span>{content}</div>', unsafe_allow_html=True)

# ── CHARTS ─────────────────────────────────────────────────────────────────────
def plot_master(df, ticker, entry_z, exit_z):
    fig = plt.figure(figsize=(17,13)); fig.patch.set_facecolor("#000000")
    gs = gridspec.GridSpec(5,1,height_ratios=[4,1.1,1.6,1.2,1.0],hspace=0.0,left=0.07,right=0.97,top=0.94,bottom=0.05)
    ax1=fig.add_subplot(gs[0]); ax2=fig.add_subplot(gs[1],sharex=ax1)
    ax3=fig.add_subplot(gs[2],sharex=ax1); ax4=fig.add_subplot(gs[3],sharex=ax1); ax5=fig.add_subplot(gs[4],sharex=ax1)
    for ax in [ax1,ax2,ax3,ax4,ax5]:
        ax.set_facecolor("#000000"); ax.grid(True,alpha=1.0); ax.tick_params(labelsize=7,length=3)
        for s in ax.spines.values(): s.set_color("#141414")
    x = df.index

    # Panel 1: Price
    ax1.fill_between(x,df["upper"],df["upper_1sd"],alpha=0.05,color=RED)
    ax1.fill_between(x,df["lower_1sd"],df["lower"],alpha=0.05,color=GREEN)
    ax1.fill_between(x,df["upper_1sd"],df["lower_1sd"],alpha=0.03,color=CYAN)
    ax1.plot(x,df["upper"],color=RED,lw=0.6,linestyle="--",alpha=0.6)
    ax1.plot(x,df["lower"],color=GREEN,lw=0.6,linestyle="--",alpha=0.6)
    ax1.plot(x,df["mean"],color=AMBER,lw=1.0,linestyle="--",alpha=0.8,label="Rolling Mean — reversion target")
    ax1.plot(x,df["ma50"],color=MID,lw=0.7,alpha=0.5,label="50D MA — trend direction")
    ax1.plot(x,df["Close"],color=WHITE,lw=1.4,zorder=4,label="Close Price")
    buys=df[df["signal"]==1]; sells=df[df["signal"]==-1]
    ax1.scatter(buys.index,buys["Close"],marker="^",color=GREEN,s=50,zorder=6,linewidths=0,label="▲ BUY — oversold")
    ax1.scatter(sells.index,sells["Close"],marker="v",color=RED,s=50,zorder=6,linewidths=0,label="▼ SHORT — overbought")
    latest=float(df["Close"].iloc[-1]); chg=float((df["Close"].iloc[-1]/df["Close"].iloc[-2]-1)*100)
    ax1.set_title(f"{ticker.replace('.NS','')}   ₹{latest:,.2f}   {'▲' if chg>=0 else '▼'} {abs(chg):.2f}%     ·     Bollinger Band Mean Reversion     ·     Entry Z=±{entry_z}σ   Exit Z=±{exit_z}σ   Window={WINDOW}D",
                  color=WHITE,fontsize=9,loc="left",pad=14)
    ax1.set_ylabel("Price  (₹)",labelpad=10)
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"₹{v:,.0f}"))
    ax1.legend(handles=[Line2D([0],[0],color=WHITE,lw=1.4,label="Price"),
                         Line2D([0],[0],color=AMBER,lw=1.0,linestyle="--",label="Mean (target)"),
                         Line2D([0],[0],color=MID,lw=0.7,label="50D MA"),
                         Line2D([0],[0],color=RED,lw=0.8,linestyle="--",label=f"Upper {entry_z}σ"),
                         Line2D([0],[0],color=GREEN,lw=0.8,linestyle="--",label=f"Lower {entry_z}σ"),
                         Line2D([0],[0],marker="^",color=GREEN,lw=0,markersize=6,label="BUY"),
                         Line2D([0],[0],marker="v",color=RED,lw=0,markersize=6,label="SHORT")],
               loc="upper left",ncol=7,framealpha=0.9,fontsize=7)
    ax1.text(0.002,0.98,"PANEL 1  ·  PRICE + BOLLINGER BANDS",transform=ax1.transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    plt.setp(ax1.get_xticklabels(),visible=False)

    # Panel 2: Volume
    vc=[GREEN if c>=o else RED for c,o in zip(df["Close"],df["Open"])]
    ax2.bar(x,df["Volume"],color=vc,alpha=0.5,width=1.0)
    ax2.plot(x,df["Volume"].rolling(20).mean(),color=AMBER,lw=0.8,alpha=0.7)
    ax2.set_ylabel("Volume",labelpad=10)
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"{v/1e6:.0f}M"))
    ax2.text(0.002,0.90,"PANEL 2  ·  VOLUME  ·  Green=up day  Red=down day  ·  Amber=20D average  ·  Spike on signal day = caution",
             transform=ax2.transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    plt.setp(ax2.get_xticklabels(),visible=False)

    # Panel 3: Z-Score
    ax3.plot(x,df["z"],color=CYAN,lw=1.0,alpha=0.9,zorder=3)
    ax3.fill_between(x,df["z"],0,where=df["z"]>entry_z,alpha=0.2,color=RED,label=f"Overbought  Z>+{entry_z}")
    ax3.fill_between(x,df["z"],0,where=df["z"]<-entry_z,alpha=0.2,color=GREEN,label=f"Oversold  Z<-{entry_z}")
    ax3.fill_between(x,df["z"],0,where=(df["z"]>=-entry_z)&(df["z"]<=entry_z),alpha=0.03,color=CYAN)
    ax3.axhline(entry_z,color=RED,lw=0.7,linestyle="--",alpha=0.7)
    ax3.axhline(-entry_z,color=GREEN,lw=0.7,linestyle="--",alpha=0.7)
    ax3.axhline(exit_z,color=LIGHT,lw=0.4,linestyle=":",alpha=0.5)
    ax3.axhline(-exit_z,color=LIGHT,lw=0.4,linestyle=":",alpha=0.5)
    ax3.axhline(0,color=DIM,lw=0.8)
    ax3.set_ylim(-4.5,4.5); ax3.set_ylabel("Z-Score",labelpad=10)
    ax3.set_yticks([-entry_z,-exit_z,0,exit_z,entry_z])
    ax3.set_yticklabels([f"-{entry_z}σ",f"-{exit_z}σ","0",f"+{exit_z}σ",f"+{entry_z}σ"])
    ax3.legend(loc="upper right",fontsize=7,ncol=2)
    ax3.text(0.002,0.95,f"PANEL 3  ·  Z-SCORE  ·  How many std deviations price is from mean  ·  Z<-{entry_z} = BUY  Z>+{entry_z} = SHORT  ·  Z within ±{exit_z} = EXIT trade",
             transform=ax3.transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    plt.setp(ax3.get_xticklabels(),visible=False)

    # Panel 4: RSI
    ax4.plot(x,df["rsi"],color=AMBER,lw=0.9)
    ax4.fill_between(x,df["rsi"],70,where=df["rsi"]>=70,alpha=0.18,color=RED)
    ax4.fill_between(x,df["rsi"],30,where=df["rsi"]<=30,alpha=0.18,color=GREEN)
    ax4.axhline(70,color=RED,lw=0.6,linestyle="--",alpha=0.7)
    ax4.axhline(30,color=GREEN,lw=0.6,linestyle="--",alpha=0.7)
    ax4.axhline(50,color=DIM,lw=0.5)
    cur_rsi=float(df["rsi"].iloc[-1]); rsi_c=RED if cur_rsi>70 else (GREEN if cur_rsi<30 else LIGHT)
    ax4.annotate(f"NOW: {cur_rsi:.0f}",xy=(x[-1],cur_rsi),xytext=(6,0),textcoords="offset points",color=rsi_c,fontsize=7,family="monospace",va="center")
    ax4.text(0.002,0.02,f"RSI (Relative Strength Index)  ·  Momentum indicator 0–100  ·  <30 oversold confirms BUY  ·  >70 overbought confirms SHORT  ·  Current: {cur_rsi:.0f}",
             transform=ax4.transAxes,color=MID,fontsize=6.5,family="monospace",va="bottom")
    ax4.set_ylim(0,100); ax4.set_ylabel("RSI (14)",labelpad=10); ax4.set_yticks([30,50,70])
    plt.setp(ax4.get_xticklabels(),visible=False)

    # Panel 5: ATR
    ax5.plot(x,df["atr"],color=LIGHT,lw=0.85)
    ax5.fill_between(x,df["atr"],alpha=0.08,color=LIGHT)
    cur_atr=float(df["atr"].iloc[-1]); sl=float(df["Close"].iloc[-1])-1.5*cur_atr
    ax5.text(0.002,0.85,f"ATR (Average True Range)  ·  Avg daily price move in ₹  ·  Current ATR: ₹{cur_atr:.1f}  ·  Suggested Stop Loss = ₹{sl:,.0f}  (Entry − 1.5×ATR)",
             transform=ax5.transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    ax5.set_ylabel("ATR (14)",labelpad=10)
    ax5.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"₹{v:.1f}"))
    fig.text(0.07,0.005,f"Yahoo Finance/NSE  ·  Entry:|Z|>{entry_z}σ  ·  Exit:|Z|<{exit_z}σ  ·  Trend Filter:{TREND_THR}%/5D  ·  All panels share same time axis",
             fontsize=6.5,color=MID,family="monospace")
    return fig

def plot_equity(edf, tdf, capital, ticker, df_full):
    if tdf.empty or edf.empty: return None
    eq=edf["equity"]; daily_ret=eq.pct_change().dropna()
    roll_max=eq.cummax(); dd=(eq-roll_max)/roll_max*100
    bnh=capital*(df_full["Close"]/float(df_full["Close"].iloc[0]))
    fig,axes=plt.subplots(3,1,figsize=(17,10),gridspec_kw={"height_ratios":[3,1.5,1.5],"hspace":0.0})
    fig.patch.set_facecolor("#000000")
    for ax in axes:
        ax.set_facecolor("#000000"); ax.grid(True,alpha=1.0)
        for s in ax.spines.values(): s.set_color("#141414")
    axes[0].plot(eq.index,eq,color=CYAN,lw=1.8,label="Strategy Equity",zorder=3)
    axes[0].plot(bnh.index,bnh,color=MID,lw=1.0,linestyle="--",label="Buy & Hold Benchmark",alpha=0.7)
    axes[0].axhline(capital,color=DIM,lw=0.7,linestyle=":")
    axes[0].fill_between(eq.index,eq,capital,where=eq>=capital,alpha=0.07,color=GREEN)
    axes[0].fill_between(eq.index,eq,capital,where=eq<capital,alpha=0.07,color=RED)
    axes[0].set_ylabel("Portfolio Value  (₹)",labelpad=10)
    axes[0].set_title(f"EQUITY CURVE  ·  {ticker}  ·  Starting ₹{capital:,.0f}  ·  Cyan=Strategy  /  Grey dashed=Buy & Hold",loc="left",fontsize=8,color=WHITE)
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"₹{v:,.0f}"))
    axes[0].legend(loc="upper left",fontsize=7.5)
    axes[0].text(0.002,0.04,"EQUITY CURVE  ·  Growth of starting capital if every signal was followed  ·  Green fill = above start  ·  Red fill = below start",
                 transform=axes[0].transAxes,color=MID,fontsize=6.5,family="monospace")
    plt.setp(axes[0].get_xticklabels(),visible=False)
    axes[1].fill_between(dd.index,dd,0,alpha=0.55,color=RED); axes[1].plot(dd.index,dd,color=RED,lw=0.6)
    axes[1].axhline(dd.min(),color=RED,lw=0.7,linestyle="--",alpha=0.7,label=f"Max Drawdown: {dd.min():.1f}%")
    axes[1].set_ylabel("Drawdown  (%)",labelpad=10); axes[1].legend(loc="lower left",fontsize=7.5)
    axes[1].text(0.002,0.92,"DRAWDOWN  ·  How much strategy fell from its peak at each point  ·  Shallower is better  ·  Dashed = worst ever",
                 transform=axes[1].transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    plt.setp(axes[1].get_xticklabels(),visible=False)
    rs=daily_ret.rolling(63).apply(lambda r:(r.mean()/r.std())*np.sqrt(252) if r.std()>0 else 0)
    axes[2].plot(rs.index,rs,color=AMBER,lw=0.9)
    axes[2].axhline(0,color=GREY,lw=0.6); axes[2].axhline(1,color=GREEN,lw=0.5,linestyle="--",alpha=0.5,label="Sharpe=1 (good)")
    axes[2].axhline(2,color=CYAN,lw=0.5,linestyle="--",alpha=0.4,label="Sharpe=2 (excellent)")
    axes[2].fill_between(rs.index,rs,0,where=rs>=0,alpha=0.07,color=GREEN)
    axes[2].fill_between(rs.index,rs,0,where=rs<0,alpha=0.07,color=RED)
    axes[2].set_ylabel("Rolling Sharpe (63D)",labelpad=10); axes[2].legend(loc="upper left",fontsize=7.5,ncol=2)
    axes[2].text(0.002,0.92,"ROLLING SHARPE  ·  Return vs Risk over last 63 trading days  ·  Above 1 good  ·  Above 2 excellent  ·  Below 0 = losing period",
                 transform=axes[2].transAxes,color=MID,fontsize=6.5,family="monospace",va="top")
    fig.text(0.07,0.005,"Risk-free rate: 6.5% p.a. (10Y G-Sec)  ·  Rolling Sharpe window: 63 trading days = 1 quarter",fontsize=6.5,color=MID,family="monospace")
    return fig

def plot_trades(tdf):
    if tdf.empty: return None
    fig=plt.figure(figsize=(17,9)); fig.patch.set_facecolor("#000000")
    gs=gridspec.GridSpec(2,3,hspace=0.5,wspace=0.35,left=0.07,right=0.97,top=0.91,bottom=0.08)
    ax1=fig.add_subplot(gs[0,:2]); ax2=fig.add_subplot(gs[0,2])
    ax3=fig.add_subplot(gs[1,:2]); ax4=fig.add_subplot(gs[1,2])
    for ax in [ax1,ax2,ax3,ax4]:
        ax.set_facecolor("#000000"); ax.grid(True,alpha=1.0)
        for s in ax.spines.values(): s.set_color("#141414")
    tdf=tdf.reset_index(drop=True)
    colors=[GREEN if p>0 else RED for p in tdf["P&L ₹"]]
    ax1.bar(tdf.index+1,tdf["P&L ₹"],color=colors,alpha=0.75,width=0.7)
    ax1.axhline(0,color=MID,lw=0.8)
    ax1.axhline(tdf["P&L ₹"].mean(),color=AMBER,lw=0.9,linestyle="--",label=f"Avg P&L: ₹{tdf['P&L ₹'].mean():.0f}")
    ax1.set_xlabel("Trade Number",labelpad=6); ax1.set_ylabel("P&L  (₹)",labelpad=8)
    ax1.set_title("P&L PER TRADE  ·  Each bar = one completed trade  ·  Green=winner  Red=loser  ·  Amber=average",loc="left",fontsize=8)
    ax1.legend(fontsize=7.5); ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"₹{v:,.0f}"))
    ax2.hist(tdf["P&L ₹"],bins=18,color=CYAN,alpha=0.65,edgecolor="#000000",linewidth=0.5)
    ax2.axvline(0,color=MID,lw=0.8)
    ax2.axvline(tdf["P&L ₹"].mean(),color=AMBER,lw=1.0,linestyle="--",label=f"Mean: ₹{tdf['P&L ₹'].mean():.0f}")
    ax2.axvline(tdf["P&L ₹"].median(),color=CYAN,lw=0.8,linestyle=":",label=f"Median: ₹{tdf['P&L ₹'].median():.0f}")
    ax2.set_xlabel("P&L  (₹)",labelpad=6); ax2.set_ylabel("Frequency",labelpad=8)
    ax2.set_title("P&L DISTRIBUTION\nHow spread out your wins and losses are",loc="left",fontsize=8); ax2.legend(fontsize=7)
    cum=tdf["P&L ₹"].cumsum()
    ax3.plot(tdf.index+1,cum,color=CYAN,lw=1.5,zorder=3)
    ax3.fill_between(tdf.index+1,cum,0,where=cum>=0,alpha=0.1,color=GREEN)
    ax3.fill_between(tdf.index+1,cum,0,where=cum<0,alpha=0.1,color=RED)
    ax3.axhline(0,color=MID,lw=0.8)
    ax3.set_xlabel("Trade Number",labelpad=6); ax3.set_ylabel("Cumulative P&L  (₹)",labelpad=8)
    ax3.set_title("CUMULATIVE P&L  ·  Running total of all profits and losses added together",loc="left",fontsize=8)
    ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"₹{v:,.0f}"))
    wins=(tdf["P&L ₹"]>0).sum(); losses=(tdf["P&L ₹"]<=0).sum()
    ax4.pie([wins,losses],labels=[f"WIN\n{wins}",f"LOSS\n{losses}"],colors=[GREEN,RED],
            autopct="%1.0f%%",startangle=90,wedgeprops={"edgecolor":"#000000","linewidth":2},
            textprops={"color":WHITE,"fontsize":9,"family":"monospace"})
    ax4.set_title(f"WIN / LOSS\n{wins/(wins+losses)*100:.0f}% win rate",loc="center",fontsize=8,color=WHITE); ax4.set_facecolor("#000000"); ax4.grid(False)
    fig.suptitle(f"TRADE ANALYSIS  ·  {len(tdf)} Trades  ·  Total P&L: ₹{tdf['P&L ₹'].sum():,.0f}  ·  Best: ₹{tdf['P&L ₹'].max():,.0f}  ·  Worst: ₹{tdf['P&L ₹'].min():,.0f}",
                 color=WHITE,fontsize=9,x=0.07,ha="left",y=0.97)
    return fig

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""<div style='padding:20px 0 8px 0'>
      <div style='font-family:DM Mono,monospace;font-size:14px;letter-spacing:3px;color:#e8e8e8'>◈ MEAN REVERSION</div>
      <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-top:4px'>NSE EQUITIES  ·  v3.0</div>
    </div>""", unsafe_allow_html=True)
    st.markdown("---")
    mode = st.radio("", ["Single Stock Analysis","Nifty 50 Live Scanner"], label_visibility="collapsed")
    st.markdown("---")
    if mode=="Single Stock Analysis":
        TICKER = st.text_input("TICKER SYMBOL", value="RELIANCE.NS", help="Any NSE stock + .NS  e.g. HDFCBANK.NS  TCS.NS").upper()
        PERIOD = st.selectbox("DATA PERIOD", ["6mo","1y","2y","5y"], index=2)
    else:
        TICKER="SCANNER"; PERIOD="3mo"
    st.markdown("---")
    st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;padding:4px 0 8px 0'>STRATEGY PARAMETERS</div>""", unsafe_allow_html=True)
    WINDOW   = st.slider("LOOKBACK WINDOW (days)", 5, 200, 20, help="Days of history to compute rolling mean. 20 = standard. 50 = quarterly. 200 = long-term trend mean.")
    ENTRY_Z  = st.slider("ENTRY Z-SCORE (±σ)", 0.5, 3.5, 2.0, 0.1, help="How extreme price must be to signal. 2.0 = 2 std deviations from mean.")
    EXIT_Z   = st.slider("EXIT Z-SCORE (±σ)", 0.0, 1.5, 0.5, 0.1, help="How close to mean before exiting. 0.5 = almost back to normal.")
    TREND_THR= st.slider("TREND FILTER (%/5D)", 0.5, 3.0, 1.5, 0.1, help="Blocks signals if 50D MA moves more than this % in 5 days.")
    st.markdown("---")
    st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;padding:4px 0 8px 0'>BACKTEST SETTINGS</div>""", unsafe_allow_html=True)
    CAPITAL  = st.number_input("STARTING CAPITAL (₹)", value=100000, step=10000)
    st.markdown("---")
    run_btn  = st.button("▶  RUN  ANALYSIS", use_container_width=True)
    st.markdown("""<div style='margin-top:20px;font-family:DM Mono,monospace;font-size:9px;line-height:2.2;color:#888'>
    WINDOW  → memory of the mean<br>ENTRY Z → signal sensitivity<br>EXIT Z  → profit capture point<br>TREND   → safety filter<br>
    ───────────────────<br>DEFAULTS  Window:20  Z:2.0<br>Exit:0.5  Trend:1.5
    </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MAIN — HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""<div style='margin-bottom:4px'>
  <span style='font-family:DM Mono,monospace;font-size:18px;letter-spacing:4px;color:#e8e8e8;font-weight:400'>MEAN REVERSION ENGINE</span>
  <span style='font-family:DM Mono,monospace;font-size:10px;letter-spacing:2px;color:#666;margin-left:20px'>NSE EQUITIES  ·  BOLLINGER BAND  ·  Z-SCORE  ·  RSI  ·  ATR  ·  BACKTEST  ·  SCANNER</span>
</div>""", unsafe_allow_html=True)
st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# WHAT IS THIS APP — ALWAYS VISIBLE EXPLAINER
# ══════════════════════════════════════════════════════════════════════════════
with st.expander("  ◈  WHAT IS THIS APP?  —  START HERE IF YOU ARE NEW  (click to expand)", expanded=False):
    c1,c2 = st.columns(2)
    with c1:
        excard("What is Mean Reversion?",
            """<strong>The core idea: prices tend to drift back to their historical average.</strong><br><br>
            When a stock moves unusually far <em>above</em> its mean, it's likely to fall back.
            When it falls unusually far <em>below</em>, it's likely to bounce up.<br><br>
            This app detects those extreme moments using maths and signals when to act.
            The mean line (amber dashed line on the chart) is always the target — 
            you enter when price is far from it, and exit when it returns.""")
        excard("What is the Z-Score?  (most important number)",
            """<strong>Z = (Price − Rolling Mean) ÷ Standard Deviation</strong><br><br>
            It answers: <em>how unusual is today's price compared to recent history?</em><br><br>
            <strong style='color:#e8e8e8'>Z = 0</strong> → price is exactly at its average. Neutral.<br>
            <strong style='color:#ff4455'>Z = +2.0</strong> → price is 2 standard deviations ABOVE average → overbought → SHORT signal<br>
            <strong style='color:#00e676'>Z = −2.0</strong> → price is 2 standard deviations BELOW average → oversold → BUY signal<br><br>
            <strong>The more extreme the Z-score, the stronger the signal.</strong>
            Z = −2.5 is a stronger BUY than Z = −2.0. Z = −3.0 is even stronger.""")
        excard("What is RSI?  (confirmation tool)",
            """<strong>Relative Strength Index — measures momentum on a scale of 0 to 100.</strong><br><br>
            RSI shows whether the stock has been rising or falling quickly in recent days.<br><br>
            <strong style='color:#00e676'>RSI below 30</strong> = stock is oversold = confirms a BUY signal from Z-score<br>
            <strong style='color:#ff4455'>RSI above 70</strong> = stock is overbought = confirms a SHORT signal from Z-score<br>
            RSI near 50 = neutral momentum, no strong confirmation<br><br>
            <strong>Rule: only trade when BOTH Z-score and RSI agree.</strong>
            If Z says buy but RSI is 60, skip it. Wait for both to align.""")
    with c2:
        excard("What are Bollinger Bands?",
            """<strong>Visual bands drawn ±N standard deviations around the rolling mean.</strong><br><br>
            On the chart you will see:<br>
            <strong style='color:#ffb300'>Amber dashed line</strong> = rolling mean = your <strong>profit target</strong><br>
            <strong style='color:#ff4455'>Red dashed line</strong> = upper band = SHORT zone (price is too high here)<br>
            <strong style='color:#00e676'>Green dashed line</strong> = lower band = BUY zone (price is too low here)<br><br>
            When price touches the green band and turns upward — that's your BUY entry.
            When it returns to the amber mean — that's your exit and profit.""")
        excard("What is ATR and how do you use it?",
            """<strong>Average True Range — the average daily price move in rupees.</strong><br><br>
            ATR tells you how volatile the stock is. You use it to calculate your stop loss
            so you know exactly when to cut a losing trade.<br><br>
            <strong>Stop Loss formula: Entry Price − (1.5 × ATR)</strong><br><br>
            Example: You buy at ₹1,640. ATR = ₹28.<br>
            Stop Loss = ₹1,640 − (1.5 × ₹28) = <strong style='color:#ff4455'>₹1,598</strong><br><br>
            If price hits ₹1,598, exit immediately. No exceptions. This is how you limit losses.""")
        excard("What is the Equity Curve?",
            """<strong>A line showing how your money would have grown if you followed every signal.</strong><br><br>
            Starting with ₹1,00,000, the equity curve rises when trades win and falls when they lose.
            It is compared directly against <strong>Buy & Hold</strong> — simply buying the stock and doing nothing.<br><br>
            If the strategy's cyan line stays above the grey Buy & Hold line,
            the strategy is adding value over simply holding the stock.""")

    st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
    st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;padding:12px 0 8px 0'>
    THE 6-POINT CHECKLIST  ·  GO THROUGH THIS BEFORE EVERY TRADE</div>""", unsafe_allow_html=True)

    checks=[
        ("01","SIGNAL EXISTS","Scanner or chart shows BUY ▲ or SHORT ▼","#e8e8e8"),
        ("02","Z-SCORE EXTREME",f"Z < −{ENTRY_Z} for BUY  or  Z > +{ENTRY_Z} for SHORT. Higher |Z| = stronger.","#00ffcc"),
        ("03","RSI CONFIRMS","RSI below 40 for BUY. RSI above 60 for SHORT. Both indicators must agree.","#ffb300"),
        ("04","VOLUME NORMAL","No massive spike on signal day. Big spike = news event. Skip those.","#e8e8e8"),
        ("05","NO MAJOR NEWS","Google the stock. No earnings, fraud, downgrade, or major announcements.","#e8e8e8"),
        ("06","STOP LOSS SET","Entry − 1.5×ATR = your stop loss. If price hits it, exit immediately.","#ff4455"),
    ]
    cols=st.columns(6)
    for col,(num,title,body,cc) in zip(cols,checks):
        col.markdown(f"""<div style='background:#080808;border:1px solid #141414;border-top:2px solid {cc}22;
                         border-radius:4px;padding:14px;min-height:155px'>
          <div style='font-family:DM Mono,monospace;font-size:20px;color:{cc}18;font-weight:700;margin-bottom:4px'>{num}</div>
          <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:1.5px;color:{cc};margin-bottom:8px'>{title}</div>
          <div style='font-family:DM Sans,sans-serif;font-size:11px;color:#aaa;line-height:1.65'>{body}</div>
        </div>""", unsafe_allow_html=True)

with st.expander("  ◈  WHAT DO MY CURRENT PARAMETERS MEAN?  (click to expand)", expanded=False):
    pc1,pc2,pc3,pc4=st.columns(4)
    with pc1:
        excard(f"Lookback Window = {WINDOW} days",
            f"""The strategy looks back <strong>{WINDOW} days</strong> to calculate what a "normal" price is.<br><br>
            Every day, this window moves forward — dropping the oldest day and adding today.
            The average of these {WINDOW} days is the amber line on your chart.<br><br>
            <strong>Lower than 20:</strong> very fast mean, more signals, more noise.<br>
            <strong>Higher than 30:</strong> slow mean, fewer but more reliable signals.""")
    with pc2:
        excard(f"Entry Z-Score = ±{ENTRY_Z}σ",
            f"""A trade signal fires only when price is more than <strong>{ENTRY_Z} standard deviations</strong> from its {WINDOW}-day mean.<br><br>
            Statistically this happens roughly <strong>{'5' if ENTRY_Z>=2.0 else '15'}% of all trading days</strong> — 
            so these are genuinely unusual price moves, not random noise.<br><br>
            <strong style='color:#00e676'>Z &lt; −{ENTRY_Z} → BUY</strong> (price too low)<br>
            <strong style='color:#ff4455'>Z &gt; +{ENTRY_Z} → SHORT</strong> (price too high)""")
    with pc3:
        excard(f"Exit Z-Score = ±{EXIT_Z}σ",
            f"""You exit the trade when Z returns within <strong>±{EXIT_Z}σ</strong> of the mean.<br><br>
            This means the price has reverted almost all the way back to its average — 
            the reversion move has played out and you take your profit.<br><br>
            Your visual target on the chart is the <strong style='color:#ffb300'>amber dashed mean line</strong>.
            Exit Z = {EXIT_Z} means you lock in gains slightly before reaching it.""")
    with pc4:
        excard(f"Trend Filter = {TREND_THR}%/5D",
            f"""If the 50-day MA moves more than <strong>{TREND_THR}%</strong> in any 5-day window, 
            the stock is trending and <strong>all signals are blocked.</strong><br><br>
            This is your most important protection. Mean reversion completely fails 
            in a strong trend — you would be fighting the market direction.<br><br>
            This filter ensures you only trade when the stock is genuinely range-bound.""")

st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SCANNER MODE
# ══════════════════════════════════════════════════════════════════════════════
if mode=="Nifty 50 Live Scanner":
    st.markdown("""<div class='seclabel'>NIFTY 50 LIVE SCANNER  ·  Scans all stocks right now  ·  Only shows signals that passed all filters</div>""", unsafe_allow_html=True)
    excard("How to use the Scanner",
        """Run this each morning before market opens. It checks every major Nifty 50 stock and shows only those 
        with an active Z-score signal <strong>that also passed the trend filter</strong>.<br><br>
        Look for <strong>RSI Confirm = ✓</strong> — these are highest quality signals where both Z-score and RSI agree.
        Note the Z-Score column: more negative = stronger BUY. More positive = stronger SHORT.<br><br>
        Once you find a signal here, take that ticker, switch to <strong>Single Stock Analysis</strong>, 
        and run a full analysis before making any decision.""")
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    if run_btn:
        progress_bar=st.progress(0); status=st.empty(); results=[]
        for i,ticker in enumerate(NIFTY50):
            progress_bar.progress((i+1)/len(NIFTY50))
            status.markdown(f"<span style='font-family:DM Mono,monospace;font-size:10px;color:#aaa;letter-spacing:1px'>SCANNING  {ticker.replace('.NS','')}  [{i+1}/{len(NIFTY50)}]</span>", unsafe_allow_html=True)
            try:
                raw=yf.download(ticker,period="3mo",interval="1d",progress=False,auto_adjust=True)
                if len(raw)<WINDOW+15: continue
                close=raw["Close"].squeeze(); mean=close.rolling(WINDOW).mean(); std=close.rolling(WINDOW).std()
                z=(close-mean)/std; delta=close.diff()
                gain=delta.clip(lower=0).rolling(14).mean(); loss=(-delta.clip(upper=0)).rolling(14).mean()
                rsi=100-(100/(1+gain/loss.replace(0,np.nan)))
                ma50=close.rolling(50).mean(); slope=ma50.diff(5)/ma50.shift(5)*100
                lz,lp,lr,lt=float(z.iloc[-1]),float(close.iloc[-1]),float(rsi.iloc[-1]),float(slope.iloc[-1])
                if abs(lz)>=ENTRY_Z and abs(lt)<=TREND_THR:
                    rsi_ok = (lz<0 and lr<40) or (lz>0 and lr>60)
                    results.append({"Ticker":ticker.replace(".NS",""),"Price (₹)":round(lp,2),
                                    "Z-Score":round(lz,2),"RSI":round(lr,1),
                                    "RSI Confirm":"✓" if rsi_ok else "✗",
                                    "Trend %/5D":round(lt,2),"Signal":"BUY ▲" if lz<0 else "SHORT ▼",
                                    "Strength":round(abs(lz),2)})
            except Exception: pass
        progress_bar.empty(); status.empty()
        if not results:
            st.markdown("""<div class='excard' style='text-align:center;padding:30px'>
              <strong>No signals found today.</strong><br><br>
              <span>Markets are in equilibrium — no stock is at an extreme Z-score that also passed the trend filter.
              Try lowering the Entry Z-Score in the sidebar, or check again tomorrow.</span></div>""", unsafe_allow_html=True)
        else:
            rdf=(pd.DataFrame(results).sort_values("Strength",ascending=False).drop(columns=["Strength"]).reset_index(drop=True))
            buys=rdf[rdf["Signal"].str.contains("BUY")]; shorts=rdf[rdf["Signal"].str.contains("SHORT")]
            c1,c2,c3,c4=st.columns(4)
            c1.metric("TOTAL SIGNALS",len(rdf),"passed all filters")
            c2.metric("BUY ▲",len(buys),"oversold stocks")
            c3.metric("SHORT ▼",len(shorts),"overbought stocks")
            c4.metric("RSI CONFIRMED",len(rdf[rdf["RSI Confirm"]=="✓"]),"both indicators agree")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-bottom:8px'>
            SIGNAL TABLE  ·  Sorted by strength  ·  RSI Confirm ✓ = Z-score and RSI both agree  ·  Prioritise these</div>""", unsafe_allow_html=True)
            st.dataframe(
                rdf.style
                .applymap(lambda v: f"color:{GREEN};font-weight:500" if "BUY" in str(v) else (f"color:{RED};font-weight:500" if "SHORT" in str(v) else ""),subset=["Signal"])
                .applymap(lambda v: f"color:{GREEN}" if v=="✓" else f"color:{RED}",subset=["RSI Confirm"])
                .format({"Price (₹)":"₹{:,.2f}","Z-Score":"{:.2f}","RSI":"{:.1f}","Trend %/5D":"{:.2f}"}),
                use_container_width=True,height=min(450,38*len(rdf)+40))
            excard("Reading the table",
                """<strong>Ticker</strong> — add .NS and paste into Single Stock mode for full analysis.<br>
                <strong>Z-Score</strong> — more negative = stronger BUY. More positive = stronger SHORT. |Z| above 2.5 is high conviction.<br>
                <strong>RSI</strong> — should be below 40 for BUY signals, above 60 for SHORT signals.<br>
                <strong>RSI Confirm ✓</strong> — both Z-score and RSI agree. These are your best signals. Prioritise ✓ rows.<br>
                <strong>Trend %/5D</strong> — how much the 50D MA moved. Close to 0 = range-bound = ideal for mean reversion.""")
    else:
        st.markdown("""<div style='text-align:center;padding:80px;font-family:DM Mono,monospace;font-size:10px;letter-spacing:3px;color:#555'>
        PRESS  ▶  RUN ANALYSIS  IN THE SIDEBAR</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SINGLE STOCK MODE
# ══════════════════════════════════════════════════════════════════════════════
else:
    if run_btn:
        with st.spinner(""):
            df_raw=fetch_stock(TICKER,PERIOD)
        if df_raw is None or df_raw.empty:
            st.error(f"Could not fetch {TICKER}. Make sure ticker ends with .NS  e.g. HDFCBANK.NS"); st.stop()
        df=add_signals(df_raw,WINDOW,ENTRY_Z,EXIT_Z,TREND_THR)
        if len(df)<10:
            st.error("Not enough data. Try a longer period or different ticker."); st.stop()
        tdf,edf=run_backtest(df,EXIT_Z,CAPITAL)
        m=compute_metrics(tdf,edf,CAPITAL)
        bnh_ret=(float(df["Close"].iloc[-1])/float(df["Close"].iloc[0])-1)*100

        # Live signal box
        cz  = float(df["z"].iloc[-1])
        cr  = float(df["rsi"].iloc[-1])
        ca  = float(df["atr"].iloc[-1])
        cp  = float(df["Close"].iloc[-1])
        cm  = float(df["mean"].iloc[-1])
        cs  = int(df["signal"].iloc[-1])          # actual signal after trend filter
        ct  = float(df["trend_slope"].iloc[-1])   # trend slope
        sl  = cp - 1.5 * ca
        sl_short = cp + 1.5 * ca
        is_trending = abs(ct) > TREND_THR

        if cs == 1:   # BUY — passed trend filter
            rsi_note = f"RSI {cr:.0f} ✓ confirms oversold" if cr < 40 else f"RSI {cr:.0f} ⚠ not yet confirming — wait for RSI to fall below 40"
            st.markdown(f"""
            <div style='background:#00e67608;border:1px solid #00e67630;border-left:3px solid #00e676;
                        border-radius:6px;padding:20px 26px;margin-bottom:16px'>
              <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2.5px;color:#00e676;margin-bottom:10px'>
                CURRENT SIGNAL  ·  ACTIVE  ·  {df.index[-1].strftime("%d %b %Y")}
              </div>
              <div style='font-family:DM Mono,monospace;font-size:26px;color:#00e676;font-weight:500;margin-bottom:12px'>
                BUY ▲ &nbsp; OVERSOLD
              </div>
              <div style='font-family:DM Sans,sans-serif;font-size:13px;color:#bbb;line-height:2.2'>
                <strong style='color:#f0f0f0'>Z-Score: {cz:.2f}σ</strong> — price is {abs(cz):.1f} standard deviations <strong style='color:#00e676'>BELOW</strong> its {WINDOW}-day mean. Statistically low. Expected to revert upward.<br>
                <strong style='color:{"#00e676" if cr<40 else "#ffb300"}'>{rsi_note}</strong><br>
                <strong style='color:#ffb300'>Profit Target: ₹{cm:,.2f}</strong> — the amber mean line on the chart. Exit when Z-score returns to ±{EXIT_Z}σ.<br>
                <strong style='color:#ff4455'>Stop Loss: ₹{sl:,.2f}</strong> — exit immediately if price falls here (entry − 1.5 × ATR of ₹{ca:.1f})
              </div>
            </div>""", unsafe_allow_html=True)

        elif cs == -1:   # SHORT — passed trend filter
            rsi_note = f"RSI {cr:.0f} ✓ confirms overbought" if cr > 60 else f"RSI {cr:.0f} ⚠ not yet confirming — wait for RSI to rise above 60"
            st.markdown(f"""
            <div style='background:#ff445508;border:1px solid #ff445530;border-left:3px solid #ff4455;
                        border-radius:6px;padding:20px 26px;margin-bottom:16px'>
              <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2.5px;color:#ff4455;margin-bottom:10px'>
                CURRENT SIGNAL  ·  ACTIVE  ·  {df.index[-1].strftime("%d %b %Y")}
              </div>
              <div style='font-family:DM Mono,monospace;font-size:26px;color:#ff4455;font-weight:500;margin-bottom:12px'>
                SHORT ▼ &nbsp; OVERBOUGHT
              </div>
              <div style='font-family:DM Sans,sans-serif;font-size:13px;color:#bbb;line-height:2.2'>
                <strong style='color:#f0f0f0'>Z-Score: {cz:.2f}σ</strong> — price is {abs(cz):.1f} standard deviations <strong style='color:#ff4455'>ABOVE</strong> its {WINDOW}-day mean. Statistically high. Expected to fall back.<br>
                <strong style='color:{"#ff4455" if cr>60 else "#ffb300"}'>{rsi_note}</strong><br>
                <strong style='color:#ffb300'>Profit Target: ₹{cm:,.2f}</strong> — the amber mean line. Price expected to revert down to here.<br>
                <strong style='color:#ff4455'>Stop Loss: ₹{sl_short:,.2f}</strong> — exit if price rises here instead (entry + 1.5 × ATR of ₹{ca:.1f})
              </div>
            </div>""", unsafe_allow_html=True)

        elif abs(cz) >= ENTRY_Z and is_trending:   # Z is extreme BUT trend filter blocked it
            st.markdown(f"""
            <div style='background:#ffb30008;border:1px solid #ffb30030;border-left:3px solid #ffb300;
                        border-radius:6px;padding:20px 26px;margin-bottom:16px'>
              <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2.5px;color:#ffb300;margin-bottom:10px'>
                SIGNAL BLOCKED  ·  TREND FILTER ACTIVE
              </div>
              <div style='font-family:DM Mono,monospace;font-size:26px;color:#ffb300;font-weight:400;margin-bottom:12px'>
                {'OVERSOLD' if cz < 0 else 'OVERBOUGHT'}  ·  TRENDING
              </div>
              <div style='font-family:DM Sans,sans-serif;font-size:13px;color:#bbb;line-height:2.2'>
                <strong style='color:#f0f0f0'>Z-Score: {cz:.2f}σ</strong> — price is extreme but the <strong style='color:#ffb300'>Trend Filter blocked this signal.</strong><br>
                The 50-day moving average is moving <strong style='color:#ffb300'>{abs(ct):.1f}%</strong> in 5 days (your threshold is {TREND_THR}%) — this stock is trending strongly {'downward' if ct < 0 else 'upward'}.<br>
                <strong>Why this matters:</strong> Mean reversion fails in trending markets. Fighting this trend is dangerous.<br>
                <strong style='color:#ffb300'>What to do:</strong> Either wait for the trend to slow down, or lower the Trend Filter slider in the sidebar (not recommended).
              </div>
            </div>""", unsafe_allow_html=True)

        else:   # genuinely neutral — Z not extreme
            distance_to_buy  = abs(cz - (-ENTRY_Z))
            distance_to_short = abs(cz - ENTRY_Z)
            closer = "BUY zone" if cz < 0 else "SHORT zone"
            distance = min(distance_to_buy, distance_to_short)
            st.markdown(f"""
            <div style='background:transparent;border:1px solid #1e1e1e;border-left:3px solid #2a2a2a;
                        border-radius:6px;padding:20px 26px;margin-bottom:16px'>
              <div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2.5px;color:#888;margin-bottom:10px'>
                CURRENT SIGNAL  ·  NONE  ·  {df.index[-1].strftime("%d %b %Y")}
              </div>
              <div style='font-family:DM Mono,monospace;font-size:26px;color:#666;font-weight:400;margin-bottom:12px'>
                NEUTRAL  ·  WAIT
              </div>
              <div style='font-family:DM Sans,sans-serif;font-size:13px;color:#bbb;line-height:2.2'>
                <strong style='color:#f0f0f0'>Z-Score: {cz:.2f}σ</strong> — price is within normal range. No signal until Z crosses ±{ENTRY_Z}σ.<br>
                Currently <strong style='color:#f0f0f0'>{distance:.2f}σ away</strong> from the {closer}. &nbsp;·&nbsp; RSI: <strong style='color:#f0f0f0'>{cr:.0f}</strong> &nbsp;·&nbsp; Mean: <strong style='color:#ffb300'>₹{cm:,.2f}</strong><br>
                <strong>What to do:</strong> Watch the Z-Score panel on the chart. Enter a trade only when the cyan line crosses the dashed threshold lines.
              </div>
            </div>""", unsafe_allow_html=True)

        # Metrics
        if m:
            # colour helpers
            def val_color(v, good_above=None, bad_above=None, bad_below=None):
                if good_above is not None and v >= good_above: return "#00e676"
                if bad_below  is not None and v <= bad_below:  return "#ff4455"
                if bad_above  is not None and v >= bad_above:  return "#ff4455"
                return "#f0f0f0"

            tr_col  = "#00e676" if m['total_ret'] > bnh_ret else "#ff4455"
            sh_col  = val_color(m['sharpe'],  good_above=2, bad_below=0)
            sh_lbl  = "EXCELLENT" if m['sharpe']>2 else ("GOOD" if m['sharpe']>1 else ("WEAK" if m['sharpe']>0 else "POOR"))
            so_col  = val_color(m['sortino'], good_above=2, bad_below=0)
            dd_col  = "#00e676" if m['max_dd'] > -15 else ("#ffb300" if m['max_dd'] > -25 else "#ff4455")
            dd_lbl  = "HEALTHY" if m['max_dd'] > -15 else ("MODERATE" if m['max_dd'] > -25 else "SEVERE")
            wr_col  = val_color(m['win_rate'], good_above=60, bad_below=45)
            pf_col  = val_color(m['profit_factor'], good_above=1.5, bad_below=1.0)
            pf_lbl  = "STRONG" if m['profit_factor']>2 else ("SOLID" if m['profit_factor']>1.5 else ("WEAK" if m['profit_factor']>1 else "LOSING"))

            st.markdown("""<div class='seclabel'>PERFORMANCE METRICS  ·  Simulated on historical data using your current parameters</div>""", unsafe_allow_html=True)

            metrics_html = f"""
            <div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:6px'>

              <!-- TOTAL RETURN -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {tr_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Total Return</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{tr_col};letter-spacing:-1px;margin-bottom:8px'>{m['total_ret']:.1f}%</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:#555;margin-bottom:10px'>vs Buy&Hold: <span style='color:#bbb'>{bnh_ret:+.1f}%</span></div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  (Final Value − Start) ÷ Start × 100<br><br>
                  Starting ₹{CAPITAL:,.0f} → ending at <span style='color:#f0f0f0'>₹{CAPITAL*(1+m['total_ret']/100):,.0f}</span> after {m['n_trades']} trades over the selected period.
                </div>
              </div>

              <!-- SHARPE -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {sh_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Sharpe Ratio</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{sh_col};letter-spacing:-1px;margin-bottom:8px'>{m['sharpe']:.2f}</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:{sh_col};margin-bottom:10px'>{sh_lbl}</div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  (Avg Daily Return − Risk‑Free Rate) ÷ Std Dev × √252<br><br>
                  Risk-free = 6.5% p.a. (10Y G-Sec). Tells you: for every unit of risk you took, how much return did you earn? <span style='color:#f0f0f0'>&gt;1 good · &gt;2 excellent</span>
                </div>
              </div>

              <!-- SORTINO -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {so_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Sortino Ratio</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{so_col};letter-spacing:-1px;margin-bottom:8px'>{m['sortino']:.2f}</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:#555;margin-bottom:10px'>DOWNSIDE RISK ONLY</div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  Avg Return ÷ Downside Std Dev × √252<br><br>
                  Like Sharpe, but only penalises <em>losses</em> — not upside volatility. A high Sortino with a low Sharpe means most of the volatility is positive. Higher = better.
                </div>
              </div>

              <!-- MAX DRAWDOWN -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {dd_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Max Drawdown</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{dd_col};letter-spacing:-1px;margin-bottom:8px'>{m['max_dd']:.1f}%</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:{dd_col};margin-bottom:10px'>{dd_lbl}</div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  (Trough Value − Peak Value) ÷ Peak Value × 100<br><br>
                  The largest % fall from any peak to any subsequent trough. Represents the worst-case loss you would have sat through. <span style='color:#f0f0f0'>Keep below −20%.</span>
                </div>
              </div>

              <!-- WIN RATE -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {wr_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Win Rate</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{wr_col};letter-spacing:-1px;margin-bottom:8px'>{m['win_rate']:.0f}%</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:#555;margin-bottom:10px'>{m['n_trades']} TOTAL TRADES</div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  Winning Trades ÷ Total Trades × 100<br><br>
                  Avg win: <span style='color:#00e676'>₹{m['avg_win']:,.0f}</span> &nbsp;·&nbsp; Avg loss: <span style='color:#ff4455'>₹{abs(m['avg_loss']):,.0f}</span><br>
                  Mean reversion typically has a high win rate (>60%) with small consistent gains. <span style='color:#f0f0f0'>&gt;55% healthy.</span>
                </div>
              </div>

              <!-- PROFIT FACTOR -->
              <div style='background:#080808;border:1px solid #1e1e1e;border-top:2px solid {pf_col}33;border-radius:6px;padding:16px 18px'>
                <div style='font-family:DM Mono,monospace;font-size:8.5px;letter-spacing:2px;color:#777;text-transform:uppercase;margin-bottom:10px'>Profit Factor</div>
                <div style='font-family:DM Mono,monospace;font-size:28px;font-weight:500;color:{pf_col};letter-spacing:-1px;margin-bottom:8px'>{m['profit_factor']:.2f}</div>
                <div style='font-family:DM Mono,monospace;font-size:9px;color:{pf_col};margin-bottom:10px'>{pf_lbl}</div>
                <div style='font-family:DM Sans,sans-serif;font-size:10.5px;color:#777;line-height:1.7;border-top:1px solid #151515;padding-top:8px'>
                  <span style='color:#aaa;font-weight:500'>Formula:</span><br>
                  Gross Profit ÷ Gross Loss (absolute)<br><br>
                  For every ₹1 lost across all losing trades, how many ₹ were made on winners? <span style='color:#f0f0f0'>&gt;1.5 solid · &gt;2.0 strong · &lt;1.0 losing strategy.</span>
                </div>
              </div>

            </div>
            """
            st.markdown(metrics_html, unsafe_allow_html=True)

        else:
            st.warning("No trades with current parameters. Try lowering Entry Z-Score or picking a more volatile stock.")

        st.markdown("---")

        # Tabs
        tab1,tab2,tab3,tab4=st.tabs(["  MASTER CHART  ","  EQUITY CURVE  ","  TRADE ANALYSIS  ","  TRADE LOG  "])

        with tab1:
            st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-bottom:12px'>
            MASTER CHART  ·  5 panels on same time axis  ·  Price → Volume → Z-Score → RSI → ATR</div>""", unsafe_allow_html=True)
            fig1=plot_master(df,TICKER,ENTRY_Z,EXIT_Z); st.pyplot(fig1,use_container_width=True); plt.close(fig1)
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            mc1,mc2,mc3,mc4,mc5=st.columns(5)
            with mc1: excard("Panel 1  ·  Price + Bands",f"""White=price. Amber dashed=mean (your exit target). Green/red dashed=±{ENTRY_Z}σ bands. <strong style='color:#00e676'>▲ green triangles</strong>=BUY signals. <strong style='color:#ff4455'>▼ red triangles</strong>=SHORT signals. Shaded zones show extremes.""")
            with mc2: excard("Panel 2  ·  Volume","""Green bar=price up that day. Red=down. Amber line=20-day average. <strong>Signal on normal volume = reliable.</strong> Massive spike = news event, skip that signal.""")
            with mc3: excard("Panel 3  ·  Z-Score",f"""Cyan oscillating line. Crosses <strong style='color:#00e676'>−{ENTRY_Z}σ</strong>=BUY. Crosses <strong style='color:#ff4455'>+{ENTRY_Z}σ</strong>=SHORT. Returns within <strong>±{EXIT_Z}σ</strong>=EXIT. Dotted lines = exit threshold.""")
            with mc4: excard("Panel 4  ·  RSI","""Amber line 0–100. <strong style='color:#00e676'>Below 30</strong>=oversold confirms BUY. <strong style='color:#ff4455'>Above 70</strong>=overbought confirms SHORT. Current RSI annotated at right edge. Only trade when RSI agrees with Z-score.""")
            with mc5: excard("Panel 5  ·  ATR","""Grey line=average daily price move in ₹. Higher ATR=more volatile stock=wider stop loss. <strong>Stop Loss = Entry − 1.5×ATR.</strong> Today's suggested stop loss is annotated on the chart.""")

        with tab2:
            if not tdf.empty and m:
                st.markdown(f"""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-bottom:12px'>
                EQUITY CURVE  ·  Growth of ₹{CAPITAL:,}  ·  Cyan=strategy  ·  Grey dashed=buy and hold  ·  3 panels: equity / drawdown / rolling sharpe</div>""", unsafe_allow_html=True)
                fig2=plot_equity(edf,tdf,CAPITAL,TICKER,df); 
                if fig2: st.pyplot(fig2,use_container_width=True); plt.close(fig2)
                st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
                mc1,mc2,mc3=st.columns(3)
                with mc1: excard("Returns",f"""Total Return: <strong>{m['total_ret']:.1f}%</strong><br>Annualised Return: <strong>{m['ann_ret']:.1f}%</strong><br>Annualised Volatility: <strong>{m['ann_vol']:.1f}%</strong><br>Buy & Hold: <strong>{bnh_ret:.1f}%</strong>""")
                with mc2: excard("Risk Ratios",f"""Sharpe: <strong>{m['sharpe']:.2f}</strong> (return/risk — >1 good, >2 excellent)<br>Sortino: <strong>{m['sortino']:.2f}</strong> (downside risk only)<br>Calmar: <strong>{m['calmar']:.2f}</strong> (return / max drawdown)<br>Max Drawdown: <strong style='color:#ff4455'>{m['max_dd']:.1f}%</strong>""")
                with mc3: excard("Trade Stats",f"""Total: <strong>{m['n_trades']}</strong> trades &nbsp; Win Rate: <strong>{m['win_rate']:.0f}%</strong><br>Avg Win: <strong style='color:#00e676'>₹{m['avg_win']:,.0f}</strong> &nbsp; Avg Loss: <strong style='color:#ff4455'>₹{m['avg_loss']:,.0f}</strong><br>Best Trade: <strong>₹{m['best']:,.0f}</strong><br>Worst Trade: <strong>₹{m['worst']:,.0f}</strong>""")
            else:
                st.info("No trades. Adjust Entry Z-Score.")

        with tab3:
            if not tdf.empty:
                st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-bottom:12px'>
                TRADE ANALYSIS  ·  P&L per trade  ·  Distribution  ·  Cumulative P&L  ·  Win/loss split</div>""", unsafe_allow_html=True)
                fig3=plot_trades(tdf)
                if fig3: st.pyplot(fig3,use_container_width=True); plt.close(fig3)
            else: st.info("No trades to analyse.")

        with tab4:
            if not tdf.empty:
                st.markdown("""<div style='font-family:DM Mono,monospace;font-size:9px;letter-spacing:2px;color:#aaa;margin-bottom:12px'>
                TRADE LOG  ·  Every signal executed  ·  Green=profit  Red=loss</div>""", unsafe_allow_html=True)
                st.dataframe(
                    tdf.style
                    .applymap(lambda v: f"color:{GREEN};font-weight:500" if v=="LONG" else (f"color:{RED};font-weight:500" if v=="SHORT" else ""),subset=["Type"])
                    .applymap(lambda v: f"color:{GREEN}" if isinstance(v,(int,float)) and v>0 else (f"color:{RED}" if isinstance(v,(int,float)) and v<0 else ""),subset=["P&L ₹","Return %"])
                    .format({"Entry ₹":"₹{:,.2f}","Exit ₹":"₹{:,.2f}","P&L ₹":"₹{:,.2f}","Return %":"{:.3f}%"}),
                    use_container_width=True,height=520)
                excard("Reading the Trade Log",
                    """<strong>Type</strong> — LONG = bought expecting rise. SHORT = sold expecting fall.<br>
                    <strong>Entry ₹</strong> — price when you entered the trade.<br>
                    <strong>Exit ₹</strong> — price when Z-score reverted to exit threshold and you closed.<br>
                    <strong>P&L ₹</strong> — profit or loss in rupees. Green=won. Red=lost.<br>
                    <strong>Return %</strong> — percentage return on that individual trade.""")
            else: st.info("No trades logged.")
    else:
        st.markdown("""<div style='text-align:center;padding:100px 0;font-family:DM Mono,monospace;font-size:10px;letter-spacing:3px;color:#555'>
        SELECT A TICKER  ·  SET YOUR PARAMETERS  ·  PRESS  ▶  RUN ANALYSIS</div>""", unsafe_allow_html=True)
