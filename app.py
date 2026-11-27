import random
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="NEXUS | Cloud Intelligence", page_icon="☁️", layout="wide", initial_sidebar_state="expanded")

# ---------- ADVANCED MOTION / VISUAL SYSTEM ----------
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#070b16;--panel:rgba(15,23,42,.70);--line:rgba(148,163,184,.15);--muted:#91a0ba;--cyan:#5ee7f7;--violet:#a78bfa;--green:#48e0ad;}
html,body,[class*="css"]{font-family:'Manrope',sans-serif}
.stApp{background:#070b16;color:#eef5ff;overflow-x:hidden}
.stApp:before{content:"";position:fixed;inset:-25%;z-index:0;pointer-events:none;background:radial-gradient(ellipse at 14% 20%,rgba(0,204,255,.15),transparent 27%),radial-gradient(ellipse at 82% 18%,rgba(139,92,246,.17),transparent 29%),radial-gradient(ellipse at 55% 85%,rgba(16,185,129,.08),transparent 30%);filter:blur(18px);animation:aurora 18s ease-in-out infinite alternate}
.stApp:after{content:"";position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.17;background-image:linear-gradient(rgba(148,163,184,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(148,163,184,.08) 1px,transparent 1px);background-size:58px 58px;mask-image:linear-gradient(to bottom,black,transparent 85%)}
@keyframes aurora{0%{transform:translate3d(-2%,0,0) rotate(0deg) scale(1)}100%{transform:translate3d(3%,2%,0) rotate(7deg) scale(1.12)}}
@keyframes rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(72,224,173,.35)}50%{box-shadow:0 0 0 7px rgba(72,224,173,0)}}
@keyframes shine{0%{background-position:0% 50%}100%{background-position:200% 50%}}
.block-container{position:relative;z-index:1;padding-top:1.6rem;padding-bottom:3rem;max-width:1500px}
[data-testid="stSidebar"]{background:linear-gradient(180deg,rgba(12,20,39,.98),rgba(7,12,25,.98));border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:#dce8fb}
#MainMenu,footer{visibility:hidden}
h1,h2,h3{color:#f3f7ff!important;letter-spacing:-.04em}
p, label, .stCaption{color:var(--muted)}
.hero{position:relative;overflow:hidden;padding:34px 36px 30px;border:1px solid rgba(148,163,184,.2);border-radius:26px;background:linear-gradient(115deg,rgba(15,32,57,.88),rgba(30,22,61,.72) 58%,rgba(10,40,49,.72));box-shadow:0 25px 80px rgba(0,0,0,.30),inset 0 1px 0 rgba(255,255,255,.08);animation:rise .85s cubic-bezier(.2,.8,.2,1) both}
.hero:before{content:"";position:absolute;width:360px;height:360px;right:-90px;top:-190px;border-radius:50%;background:radial-gradient(circle,rgba(94,231,247,.25),rgba(167,139,250,.10) 45%,transparent 70%);filter:blur(7px);animation:float 8s ease-in-out infinite}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(105deg,transparent 30%,rgba(255,255,255,.055) 48%,transparent 65%);background-size:220% 100%;animation:shine 9s linear infinite;pointer-events:none}
.eyebrow{font:500 10px 'DM Mono',monospace;letter-spacing:.22em;color:#72e7f4;text-transform:uppercase}
.hero h1{font-size:clamp(30px,4vw,48px);line-height:1.1;margin:12px 0 10px;background:linear-gradient(90deg,#fff,#7ceafa,#b8a3ff,#fff);background-size:220% auto;-webkit-background-clip:text;background-clip:text;color:transparent!important;animation:shine 8s linear infinite}
.hero p{max-width:690px;margin:0;color:#aabbd3;font-size:14px}
.hero-meta{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}.meta-chip{font:11px 'DM Mono',monospace;color:#b8c9df;padding:7px 11px;border:1px solid rgba(148,163,184,.2);border-radius:30px;background:rgba(7,15,30,.42)}
.section-head{display:flex;align-items:center;gap:10px;margin:30px 0 14px;font-size:17px;font-weight:800;color:#eaf3ff}.section-head:before{content:"";width:4px;height:19px;border-radius:8px;background:linear-gradient(#5ee7f7,#a78bfa);box-shadow:0 0 14px #5ee7f7}
.metric-card{position:relative;overflow:hidden;min-height:142px;padding:19px 20px;border-radius:19px;border:1px solid rgba(148,163,184,.17);background:linear-gradient(145deg,rgba(20,32,56,.88),rgba(11,18,34,.72));box-shadow:0 14px 38px rgba(0,0,0,.20);transition:transform .35s cubic-bezier(.2,.8,.2,1),border-color .35s,box-shadow .35s;animation:rise .65s both}
.metric-card:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(94,231,247,.12),transparent 42%);opacity:.8}
.metric-card:hover{transform:translateY(-7px) scale(1.015);border-color:rgba(94,231,247,.48);box-shadow:0 22px 48px rgba(0,0,0,.32),0 0 28px rgba(34,211,238,.09)}
.metric-top{display:flex;justify-content:space-between;align-items:center;color:#9bacc5;font-size:11px;font-weight:800;letter-spacing:.12em}.metric-icon{font-size:20px;filter:drop-shadow(0 0 10px rgba(94,231,247,.5))}.metric-value{font-size:31px;font-weight:800;letter-spacing:-.05em;color:#f6fbff;margin-top:15px}.metric-foot{font:10px 'DM Mono',monospace;color:#7f91ad;margin-top:4px}
.panel{border:1px solid rgba(148,163,184,.16);border-radius:20px;padding:18px 19px;background:linear-gradient(145deg,rgba(16,27,48,.78),rgba(9,16,31,.78));box-shadow:0 14px 38px rgba(0,0,0,.18);transition:border-color .3s,transform .3s}.panel:hover{border-color:rgba(167,139,250,.32);transform:translateY(-2px)}
.server-card{border:1px solid rgba(148,163,184,.16);border-radius:17px;padding:16px;background:rgba(13,23,42,.75);transition:all .3s ease;animation:rise .6s both}.server-card:hover{transform:translateY(-5px);border-color:rgba(94,231,247,.4);box-shadow:0 15px 35px rgba(0,0,0,.25)}
.server-name{font-weight:800;color:#eaf4ff;font-size:14px}.server-sub{font:10px 'DM Mono',monospace;color:#7f91ad;margin-top:4px}.server-stat{font-size:22px;font-weight:800;color:#f1f7ff;margin-top:12px}.server-label{font-size:10px;color:#8294b0;letter-spacing:.1em}
.status-dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;background:#48e0ad;animation:pulse 2s infinite}.status-dot.warn{background:#fbbf24;animation:none}.status-dot.bad{background:#fb7185;animation:pulse 1.5s infinite}
.stButton>button,.stDownloadButton>button{border-radius:11px;border:1px solid rgba(94,231,247,.28);background:linear-gradient(100deg,#087e9b,#5550b8);color:white;font-weight:800;transition:all .25s;box-shadow:0 8px 20px rgba(8,126,155,.12)}
.stButton>button:hover,.stDownloadButton>button:hover{transform:translateY(-2px);border-color:#72e7f4;box-shadow:0 10px 28px rgba(34,211,238,.22)}
[data-testid="stMetric"]{background:rgba(13,23,42,.65);padding:14px 16px;border-radius:14px;border:1px solid var(--line)}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:14px;overflow:hidden}
[data-testid="stPlotlyChart"]{border:1px solid rgba(148,163,184,.12);border-radius:16px;background:rgba(10,18,34,.36);padding:5px}
hr{border-color:rgba(148,163,184,.13)}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

SERVERS = [
    {"Server":"EC2-Web-01","Region":"us-east-1","Type":"t3.medium","Storage (GB)":120,"Monthly Cost ($)":35},
    {"Server":"EC2-DB-01","Region":"us-east-1","Type":"t3.large","Storage (GB)":250,"Monthly Cost ($)":65},
    {"Server":"EC2-App-01","Region":"ap-south-1","Type":"t3.medium","Storage (GB)":180,"Monthly Cost ($)":40},
    {"Server":"EC2-Backup-01","Region":"ap-south-1","Type":"t3.small","Storage (GB)":100,"Monthly Cost ($)":20},
    {"Server":"EC2-Analytics-01","Region":"eu-west-1","Type":"m5.large","Storage (GB)":300,"Monthly Cost ($)":85},
    {"Server":"EC2-Production-01","Region":"eu-west-1","Type":"m5.xlarge","Storage (GB)":500,"Monthly Cost ($)":130},
]

def generate_readings():
    rows=[]
    for server in SERVERS:
        cpu=round(random.uniform(15,95),1); memory=round(random.uniform(20,95),1)
        health=max(0,round(100-(cpu*.40)-(memory*.45),1))
        status="Healthy" if health>=75 else "Warning" if health>=50 else "Critical"
        rows.append({**server,"CPU Usage (%)":cpu,"Memory Usage (%)":memory,"Health Score":health,"Status":status})
    return pd.DataFrame(rows)

def record_snapshot():
    st.session_state.cloud_data=generate_readings()
    now=datetime.now(); st.session_state.last_updated=now; st.session_state.refresh_count+=1
    for _,r in st.session_state.cloud_data.iterrows():
        st.session_state.history.append({"Timestamp":now,"Server":r.Server,"CPU Usage (%)":r["CPU Usage (%)"],"Memory Usage (%)":r["Memory Usage (%)"],"Health Score":r["Health Score"]})
    st.session_state.history=st.session_state.history[-500:]

for key,default in [("cloud_data",None),("history",[]),("last_updated",datetime.now()),("refresh_count",0)]:
    if key not in st.session_state: st.session_state[key]=default
if st.session_state.cloud_data is None: record_snapshot()

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("<div style='font-size:25px;font-weight:800;letter-spacing:-1px'>☁️ NEXUS</div><div class='eyebrow'>CLOUD INTELLIGENCE</div>",unsafe_allow_html=True)
    st.divider(); st.markdown("### Control Center")
    auto=st.toggle("Live demo refresh",value=False,help="Refreshes simulated demo readings; this is not a live AWS connection.")
    interval=st.selectbox("Refresh interval",[10,15,30,60],index=1,format_func=lambda x:f"Every {x} seconds")
    if auto: st_autorefresh(interval=interval*1000,key="nexus_timer")
    if st.button("↻  Refresh telemetry",use_container_width=True): record_snapshot(); st.rerun()
    st.divider(); st.markdown("### Infrastructure filters")
    search=st.text_input("Find a server",placeholder="e.g. EC2-Web")
    regions=sorted(st.session_state.cloud_data.Region.unique().tolist())
    selected_regions=st.multiselect("Deployment regions",regions,default=regions)
    st.divider(); st.markdown("### Environment")
    st.markdown("<div class='meta-chip' style='display:inline-block'>● SIMULATED DATA</div>",unsafe_allow_html=True)
    st.caption("AWS / CloudWatch integration is not connected yet.")
    st.divider(); st.caption("Designed & developed by Akshit Bradiya")

# timed refresh after autorefresh reruns
if auto and (datetime.now()-st.session_state.last_updated).total_seconds()>=interval:
    record_snapshot(); st.rerun()

raw=st.session_state.cloud_data.copy()
filtered=raw[raw.Region.isin(selected_regions)].copy()
if search: filtered=filtered[filtered.Server.str.contains(search,case=False,na=False)]
history=pd.DataFrame(st.session_state.history)

# ---------- HERO ----------
st.markdown(f"""
<div class="hero">
 <div class="eyebrow">✦ NEXT-GENERATION INFRASTRUCTURE OBSERVABILITY</div>
 <h1>NEXUS Cloud Intelligence</h1>
 <p>One command center for cloud performance, infrastructure health and cost visibility. Monitor your simulated fleet through a cleaner, faster and more immersive interface.</p>
 <div class="hero-meta"><span class="meta-chip">◉ DEMO ENVIRONMENT</span><span class="meta-chip">⌁ {len(filtered)} ACTIVE VIEW / {len(raw)} TOTAL NODES</span><span class="meta-chip">⏱ UPDATED {st.session_state.last_updated.strftime('%I:%M:%S %p')}</span></div>
</div>
""",unsafe_allow_html=True)

# ---------- KPIs ----------
st.markdown("<div class='section-head'>Infrastructure overview</div>",unsafe_allow_html=True)
n=len(filtered); cpu=filtered["CPU Usage (%)"].mean() if n else 0; mem=filtered["Memory Usage (%)"].mean() if n else 0
cost=filtered["Monthly Cost ($)"].sum() if n else 0; health=filtered["Health Score"].mean() if n else 0
kpis=[("COMPUTE NODES",f"{n:02d}","▦","Fleet size in current view"),("AVG. CPU LOAD",f"{cpu:.1f}%","⌁","Across selected instances"),("MEMORY PRESSURE",f"{mem:.1f}%","▤","Average RAM utilization"),("MONTHLY ESTIMATE",f"${cost:,.0f}","＄","Illustrative monthly cost")]
cols=st.columns(4)
for i,(col,(label,value,ico,foot)) in enumerate(zip(cols,kpis)):
    with col: st.markdown(f"<div class='metric-card' style='animation-delay:{i*.10}s'><div class='metric-top'>{label}<span class='metric-icon'>{ico}</span></div><div class='metric-value'>{value}</div><div class='metric-foot'>{foot}</div></div>",unsafe_allow_html=True)

# ---------- HEALTH + RESOURCE CHARTS ----------
st.markdown("<div class='section-head'>Fleet health & resource telemetry</div>",unsafe_allow_html=True)
left,right=st.columns([1,1.65],gap="large")
with left:
    st.markdown("<div class='panel'>",unsafe_allow_html=True)
    st.markdown("**Fleet health distribution**")
    counts=filtered.Status.value_counts().reindex(["Healthy","Warning","Critical"],fill_value=0)
    fig=go.Figure(go.Pie(labels=counts.index,values=counts.values,hole=.76,sort=False,textinfo="none",marker=dict(colors=["#48e0ad","#fbbf24","#fb7185"],line=dict(color="#0b1220",width=4))))
    fig.update_layout(height=260,margin=dict(l=5,r=5,t=8,b=8),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#c7d5e9",family="Manrope"),showlegend=True,legend=dict(orientation="h",y=-.08,x=.05,font=dict(size=10)),annotations=[dict(text=f"{health:.0f}<br><span style='font-size:10px'>HEALTH</span>",x=.5,y=.5,showarrow=False,font=dict(size=24,color="#f4f8ff"))])
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown(f"<div style='font:11px DM Mono;color:#91a0ba'>HEALTHY {counts['Healthy']} &nbsp; / &nbsp; WARNING {counts['Warning']} &nbsp; / &nbsp; CRITICAL {counts['Critical']}</div></div>",unsafe_allow_html=True)
with right:
    st.markdown("<div class='panel'>",unsafe_allow_html=True)
    st.markdown("**Compute & memory utilization**")
    chart_df=filtered.melt(id_vars="Server",value_vars=["CPU Usage (%)","Memory Usage (%)"],var_name="Resource",value_name="Usage")
    fig=px.bar(chart_df,x="Server",y="Usage",color="Resource",barmode="group",color_discrete_map={"CPU Usage (%)":"#5ee7f7","Memory Usage (%)":"#a78bfa"},template="plotly_dark")
    fig.update_layout(height=260,margin=dict(l=5,r=5,t=10,b=5),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#aabbd3",family="Manrope",size=10),yaxis=dict(range=[0,100],gridcolor="rgba(148,163,184,.12)",title="Utilization (%)"),xaxis=dict(title="",tickangle=-15,gridcolor="rgba(0,0,0,0)"),legend=dict(orientation="h",y=1.15,x=0),bargap=.28)
    fig.update_traces(marker_line_width=0,opacity=.9)
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("<div style='font:11px DM Mono;color:#91a0ba'>RESOURCE LOAD · CURRENT SNAPSHOT</div></div>",unsafe_allow_html=True)

# ---------- SERVER CARDS ----------
st.markdown("<div class='section-head'>Compute fleet</div>",unsafe_allow_html=True)
if n:
    card_cols=st.columns(3)
    for i,(_,r) in enumerate(filtered.iterrows()):
        status_class="" if r.Status=="Healthy" else "warn" if r.Status=="Warning" else "bad"
        with card_cols[i%3]:
            st.markdown(f"""<div class='server-card' style='margin-bottom:14px;animation-delay:{(i%3)*.09}s'><div style='display:flex;justify-content:space-between;align-items:center'><div class='server-name'>{r.Server}</div><div style='font:10px DM Mono;color:#8fa2bd'><span class='status-dot {status_class}'></span>{r.Status.upper()}</div></div><div class='server-sub'>{r.Region} &nbsp;·&nbsp; {r.Type}</div><div style='display:flex;gap:25px;margin-top:12px'><div><div class='server-label'>CPU</div><div class='server-stat'>{r['CPU Usage (%)']:.1f}%</div></div><div><div class='server-label'>MEMORY</div><div class='server-stat'>{r['Memory Usage (%)']:.1f}%</div></div><div><div class='server-label'>HEALTH</div><div class='server-stat'>{r['Health Score']:.0f}</div></div></div><div style='height:5px;background:rgba(148,163,184,.13);border-radius:9px;margin-top:14px;overflow:hidden'><div style='height:100%;width:{r['Health Score']}%;background:linear-gradient(90deg,#5ee7f7,#48e0ad);border-radius:9px'></div></div></div>""",unsafe_allow_html=True)
else: st.info("No servers match the selected filters. Adjust the search or region filters.")

# ---------- HISTORY ----------
st.markdown("<div class='section-head'>Telemetry history</div>",unsafe_allow_html=True)
if not history.empty:
    hist_filtered=history[history.Server.isin(filtered.Server.tolist())]
    if not hist_filtered.empty:
        h=hist_filtered.groupby("Timestamp",as_index=False)[["CPU Usage (%)","Memory Usage (%)"]].mean().melt(id_vars="Timestamp",var_name="Metric",value_name="Usage")
        hf=px.line(h,x="Timestamp",y="Usage",color="Metric",markers=True,color_discrete_map={"CPU Usage (%)":"#5ee7f7","Memory Usage (%)":"#a78bfa"},template="plotly_dark")
        hf.update_layout(height=270,margin=dict(l=8,r=8,t=12,b=8),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#aabbd3",family="Manrope",size=10),yaxis=dict(range=[0,100],gridcolor="rgba(148,163,184,.12)",title="Utilization (%)"),xaxis=dict(title="",gridcolor="rgba(0,0,0,0)"),legend=dict(orientation="h",y=1.15,x=0))
        st.plotly_chart(hf,use_container_width=True,config={"displayModeBar":False})
    else: st.caption("History will appear after telemetry snapshots are recorded for the selected servers.")

# ---------- INVENTORY + EXPORT ----------
st.markdown("<div class='section-head'>Infrastructure inventory</div>",unsafe_allow_html=True)
if n:
    display=filtered[["Server","Region","Type","CPU Usage (%)","Memory Usage (%)","Storage (GB)","Monthly Cost ($)","Health Score","Status"]].copy()
    st.dataframe(display,use_container_width=True,hide_index=True,column_config={"CPU Usage (%)":st.column_config.ProgressColumn("CPU Usage",format="%.1f%%",min_value=0,max_value=100),"Memory Usage (%)":st.column_config.ProgressColumn("Memory",format="%.1f%%",min_value=0,max_value=100),"Health Score":st.column_config.ProgressColumn("Health",format="%.1f",min_value=0,max_value=100),"Monthly Cost ($)":st.column_config.NumberColumn("Monthly Cost",format="$%.2f")})
    st.download_button("↓  Export filtered inventory (CSV)",filtered.to_csv(index=False).encode("utf-8"),"nexus_cloud_monitoring_report.csv","text/csv")

st.divider()
st.markdown("<div style='text-align:center;padding:15px 0 5px'><div class='eyebrow'>NEXUS CLOUD INTELLIGENCE</div><div style='color:#dbeafe;font-weight:800;margin-top:8px'>Designed & developed by Akshit Bradiya</div><div style='font:10px DM Mono;color:#71829e;margin-top:6px'>CLOUD RESOURCE MONITORING · DEMO BUILD · AWS CONNECTION NOT CONFIGURED</div></div>",unsafe_allow_html=True)
