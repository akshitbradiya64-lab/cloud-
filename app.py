import random
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="NEXUS | Cloud Intelligence", page_icon="☁️", layout="wide", initial_sidebar_state="expanded")

# ---------- ADVANCED MOTION / VISUAL SYSTEM ----------
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

:root{
 --bg:#0b1020; --surface:#121a2c; --surface2:#172238;
 --line:rgba(177,193,220,.12); --line-strong:rgba(177,193,220,.20);
 --text:#edf3fc; --muted:#98a8c1; --cyan:#75d9e8;
 --violet:#a99af5; --green:#72d6b2;
}
html,body,[class*="css"]{font-family:'Manrope',sans-serif}
.stApp{
 background:
  radial-gradient(ellipse at 12% 0%,rgba(78,133,170,.14),transparent 34%),
  radial-gradient(ellipse at 88% 8%,rgba(124,103,177,.13),transparent 32%),
  linear-gradient(145deg,#0b1020 0%,#10182a 48%,#0d1424 100%);
 color:var(--text); overflow-x:hidden;
}
.stApp:before{
 content:"";position:fixed;inset:-20%;z-index:0;pointer-events:none;
 background:
  radial-gradient(ellipse at 28% 35%,rgba(70,164,180,.10),transparent 32%),
  radial-gradient(ellipse at 72% 60%,rgba(131,105,190,.10),transparent 34%);
 filter:blur(42px);opacity:.95;animation:ambientDrift 22s ease-in-out infinite alternate;
}
.stApp:after{
 content:"";position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.10;
 background-image:linear-gradient(rgba(190,205,228,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(190,205,228,.08) 1px,transparent 1px);
 background-size:64px 64px;animation:gridDrift 48s linear infinite;
 mask-image:linear-gradient(to bottom,black,transparent 72%);
}
@keyframes ambientDrift{0%{transform:translate3d(-1%,0,0) scale(1)}100%{transform:translate3d(2%,1%,0) scale(1.08)}}
@keyframes gridDrift{from{background-position:0 0,0 0}to{background-position:64px 64px,-64px -64px}}
@keyframes sheen{0%{transform:translateX(-140%) skewX(-18deg);opacity:0}15%{opacity:.45}55%{opacity:.12}100%{transform:translateX(160%) skewX(-18deg);opacity:0}}
@keyframes nodePulse{0%,100%{opacity:.55;box-shadow:0 0 0 0 rgba(117,217,232,.18)}50%{opacity:1;box-shadow:0 0 0 8px rgba(117,217,232,0)}}
@keyframes packetTravel{0%{transform:translateX(-8px);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(150px);opacity:0}}
@keyframes softRise{from{opacity:0;transform:translateY(13px)}to{opacity:1;transform:translateY(0)}}
@keyframes gentleFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes softPulse{0%,100%{box-shadow:0 0 0 0 rgba(114,214,178,.20)}50%{box-shadow:0 0 0 5px rgba(114,214,178,0)}}
.block-container{position:relative;z-index:1;padding-top:2rem;padding-bottom:3.5rem;max-width:1480px}
[data-testid="stSidebar"]{
 background:linear-gradient(180deg,rgba(17,26,44,.98),rgba(12,19,33,.98));
 border-right:1px solid var(--line);
}
[data-testid="stSidebar"] *{color:#dce6f5}
[data-testid="stSidebar"] .stMarkdown p{color:var(--muted)}
#MainMenu,footer{visibility:hidden}
h1,h2,h3{color:#f1f5fc!important;letter-spacing:-.035em}
p,label,.stCaption{color:var(--muted)}
div[data-testid="stVerticalBlock"]>div{scroll-margin-top:20px}

/* Hero: spacious, calm and readable */
.hero{
 position:relative;isolation:isolate;overflow:hidden;padding:38px 40px 34px;
 border:1px solid var(--line-strong);border-radius:25px;
 background:linear-gradient(118deg,rgba(25,42,65,.92),rgba(31,34,61,.82) 58%,rgba(19,48,55,.82));
 box-shadow:0 20px 60px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.055);
 animation:softRise .75s ease both;
}
.hero .hero-sheen{position:absolute;inset:-20% auto -20% 0;width:28%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.07),transparent);pointer-events:none;animation:sheen 11s ease-in-out infinite;z-index:0}
.hero .hero-content{position:relative;z-index:1}
.network-art{position:absolute;right:5%;top:24px;width:190px;height:132px;opacity:.75;pointer-events:none}
.network-art .hub{position:absolute;left:78px;top:49px;width:34px;height:34px;border-radius:12px;border:1px solid rgba(117,217,232,.55);background:rgba(117,217,232,.12);box-shadow:0 0 28px rgba(117,217,232,.16);display:grid;place-items:center;color:#a8edf3;font-size:17px}
.network-art .node{position:absolute;width:10px;height:10px;border-radius:50%;background:#8de5ed;box-shadow:0 0 14px rgba(117,217,232,.8);animation:nodePulse 3s ease-in-out infinite}
.network-art .n1{left:18px;top:18px}.network-art .n2{right:15px;top:20px;animation-delay:.8s}.network-art .n3{left:20px;bottom:13px;animation-delay:1.3s}.network-art .n4{right:18px;bottom:15px;animation-delay:1.8s}
.network-art:before,.network-art:after{content:"";position:absolute;left:28px;top:31px;width:135px;height:70px;border-top:1px solid rgba(117,217,232,.32);border-bottom:1px solid rgba(169,154,245,.25);transform:rotate(0deg);border-radius:50%}
.network-art:after{transform:rotate(35deg);opacity:.65}
.network-art .packet{position:absolute;left:35px;top:64px;width:5px;height:5px;border-radius:50%;background:#d7fbff;box-shadow:0 0 10px #75d9e8;animation:packetTravel 3.8s linear infinite}

.hero:before{
 content:"";position:absolute;width:330px;height:330px;right:-110px;top:-185px;border-radius:50%;
 background:radial-gradient(circle,rgba(117,217,232,.20),rgba(169,154,245,.08) 48%,transparent 72%);
 filter:blur(10px);animation:gentleFloat 10s ease-in-out infinite;
}
.hero:after{
 content:"";position:absolute;right:8%;bottom:-100px;width:240px;height:160px;
 border-radius:50%;background:rgba(117,217,232,.07);filter:blur(50px);pointer-events:none;
}
.eyebrow{font:500 10px 'DM Mono',monospace;letter-spacing:.19em;color:#91dce7;text-transform:uppercase}
.hero h1{
 position:relative;font-size:clamp(30px,4vw,46px);line-height:1.12;margin:13px 0 12px;
 background:linear-gradient(95deg,#f7fbff,#a8e7ef 48%,#c4b8fa);
 -webkit-background-clip:text;background-clip:text;color:transparent!important;
}
.hero p{position:relative;max-width:720px;margin:0;color:#b4c2d7;font-size:14px;line-height:1.8}
.hero-meta{display:flex;gap:9px;flex-wrap:wrap;margin-top:23px}
.meta-chip{
 font:10px 'DM Mono',monospace;color:#bdcce0;padding:8px 12px;
 border:1px solid rgba(177,193,220,.16);border-radius:30px;background:rgba(8,15,28,.34)
}

/* Section hierarchy */
.section-head{display:flex;align-items:center;gap:11px;margin:32px 0 16px;font-size:16px;font-weight:800;color:#eaf1fb;letter-spacing:-.02em}
.section-head:before{content:"";width:3px;height:18px;border-radius:8px;background:linear-gradient(#75d9e8,#a99af5);box-shadow:0 0 10px rgba(117,217,232,.35)}

/* KPI cards */
.metric-card{
 position:relative;overflow:hidden;min-height:136px;padding:20px 21px;
 border-radius:18px;border:1px solid var(--line);
 background:linear-gradient(145deg,rgba(25,38,60,.88),rgba(17,27,44,.90));
 box-shadow:0 10px 28px rgba(0,0,0,.16);
 transition:transform .28s ease,border-color .28s ease,box-shadow .28s ease;
 animation:softRise .6s ease both;
}
.metric-card:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(117,217,232,.11),transparent 48%);pointer-events:none}
.metric-card:after{content:"";position:absolute;top:-80%;left:-45%;width:35%;height:260%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.055),transparent);transform:rotate(18deg);animation:sheen 13s ease-in-out infinite;pointer-events:none}
.metric-card:hover{transform:translateY(-4px);border-color:rgba(117,217,232,.34);box-shadow:0 16px 34px rgba(0,0,0,.22),0 0 20px rgba(117,217,232,.05)}
.metric-top{display:flex;justify-content:space-between;align-items:center;color:#aab9ce;font-size:10px;font-weight:800;letter-spacing:.12em}
.metric-icon{font-size:19px;color:#9edee7}
.metric-value{font-size:30px;font-weight:800;letter-spacing:-.045em;color:#f3f7fd;margin-top:16px}
.metric-foot{font:10px 'DM Mono',monospace;color:#8799b4;margin-top:5px}

/* Soft glass panels */
.panel{
 border:1px solid var(--line);border-radius:18px;padding:19px 20px;
 background:linear-gradient(145deg,rgba(22,34,54,.84),rgba(15,25,42,.88));
 box-shadow:0 10px 30px rgba(0,0,0,.14);
 transition:border-color .25s ease,transform .25s ease;
}
.panel:hover{border-color:rgba(169,154,245,.25);transform:translateY(-1px)}
.server-card{
 border:1px solid var(--line);border-radius:16px;padding:17px;
 background:linear-gradient(145deg,rgba(23,36,57,.92),rgba(16,27,44,.92));
 transition:transform .25s ease,border-color .25s ease,box-shadow .25s ease;
 animation:softRise .55s ease both;
}
.server-card:hover{transform:translateY(-3px);border-color:rgba(117,217,232,.30);box-shadow:0 13px 28px rgba(0,0,0,.20)}
.server-card [style*="width:"]{transition:width .8s cubic-bezier(.2,.75,.25,1)}
.server-name{font-weight:800;color:#eaf2fc;font-size:13px}
.server-sub{font:10px 'DM Mono',monospace;color:#91a2bb;margin-top:5px}
.server-stat{font-size:21px;font-weight:800;color:#f0f5fc;margin-top:11px}
.server-label{font-size:9px;color:#8fa1bb;letter-spacing:.12em;font-weight:700}
.status-dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:7px;background:#72d6b2;animation:softPulse 2.4s infinite}
.status-dot.warn{background:#e9bd72;animation:none}
.status-dot.bad{background:#e98591;animation:softPulse 1.8s infinite}

/* Comfortable controls */
.stButton>button,.stDownloadButton>button{
 min-height:40px;border-radius:11px;border:1px solid rgba(117,217,232,.22);
 background:linear-gradient(100deg,#176c80,#57518f);color:#fff;font-weight:700;
 transition:all .22s ease;box-shadow:0 6px 16px rgba(8,30,48,.18)
}
.stButton>button:hover,.stDownloadButton>button:hover{
 transform:translateY(-1px);border-color:rgba(145,220,231,.65);
 box-shadow:0 9px 22px rgba(65,150,165,.16)
}
.stTextInput input,.stSelectbox [data-baseweb="select"],.stMultiSelect [data-baseweb="select"]{
 border-radius:10px!important
}
[data-testid="stMetric"]{background:rgba(20,32,51,.62);padding:15px 16px;border-radius:14px;border:1px solid var(--line)}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:14px;overflow:hidden}
[data-testid="stPlotlyChart"]{border:1px solid rgba(177,193,220,.10);border-radius:15px;background:rgba(11,19,33,.28);padding:5px}
hr{border-color:rgba(177,193,220,.12)}
.stAlert{border-radius:12px}
@media(max-width:900px){.hero{padding:28px 24px}.metric-value{font-size:26px}.block-container{padding-top:1.2rem}.network-art{opacity:.25;right:0;transform:scale(.8);transform-origin:top right}}
@media(max-width:620px){.network-art{display:none}.hero{padding:25px 20px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
/* NEXUS - Enterprise Header Styling */

header[data-testid="stHeader"] {
    background: #0b1020 !important;
    border-bottom: 1px solid rgba(117, 217, 232, 0.12) !important;
}

.stAppHeader {
    background: #0b1020 !important;
}


/* Hide Streamlit toolbar controls */

div[data-testid="stToolbar"] {
    display: none !important;
}

div[data-testid="stHeaderActionElements"] {
    display: none !important;
}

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
 
def build_alerts(data):
    alerts = []

    for _, server in data.iterrows():
        name = server["Server"]
        cpu = server["CPU Usage (%)"]
        memory = server["Memory Usage (%)"]
        health = server["Health Score"]

        if health < 50:
            alerts.append({
                "Server": name,
                "Severity": "Critical",
                "Metric": "Health Score",
                "Message": f"Critical server health detected. Score: {health:.1f}",
            })

        if cpu >= 80:
            alerts.append({
                "Server": name,
                "Severity": "Critical" if cpu >= 90 else "Warning",
                "Metric": "CPU",
                "Message": f"CPU utilization is {cpu:.1f}%.",
            })

        if memory >= 85:
            alerts.append({
                "Server": name,
                "Severity": "Critical" if memory >= 95 else "Warning",
                "Metric": "Memory",
                "Message": f"Memory utilization is {memory:.1f}%.",
            })

    return alerts


def record_snapshot():
    st.session_state.cloud_data=generate_readings()
    st.session_state.alerts = build_alerts(st.session_state.cloud_data)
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

# ---------- ALERT CENTER / NOTIFICATIONS ----------

for key, default in [
    ("show_alert_center", False),
    ("reviewed_alerts", set())
]:
    if key not in st.session_state:
        st.session_state[key] = default

alerts = build_alerts(filtered)

alert_keys = {
    f"{a['Server']}|{a['Metric']}|{a['Severity']}|{a['Message']}"
    for a in alerts
}

unread_alerts = len(alert_keys - st.session_state.reviewed_alerts)

critical_count = sum(
    1 for a in alerts if a["Severity"] == "Critical"
)
warning_count = sum(
    1 for a in alerts if a["Severity"] == "Warning"
)

bell_col, info_col = st.columns([1, 5])

with bell_col:
    if st.button(
        f"🔔 Notifications ({unread_alerts})",
        key="nexus_notification_button",
        use_container_width=True
    ):
        st.session_state.show_alert_center = (
            not st.session_state.show_alert_center
        )

with info_col:
    st.markdown(
        "<div style='padding:9px 4px;color:#98a8c1;"
        "font-size:12px;'>Infrastructure notifications · "
        "Simulated monitoring</div>",
        unsafe_allow_html=True
    )

if st.session_state.show_alert_center:

    st.markdown(
        "<div class='section-head'>Alert Center</div>",
        unsafe_allow_html=True
    )

    count1, count2, count3 = st.columns(3)

    count1.metric("Critical alerts", critical_count)
    count2.metric("Warnings", warning_count)
    count3.metric("Total active alerts", len(alerts))

    st.markdown("<div class='panel'>", unsafe_allow_html=True)

    if alerts:
        for index, alert in enumerate(alerts):

            severity = alert["Severity"]

            if severity == "Critical":
                st.error(
                    f"CRITICAL · {alert['Server']} · "
                    f"{alert['Metric']}\n\n{alert['Message']}"
                )

            elif severity == "Warning":
                st.warning(
                    f"WARNING · {alert['Server']} · "
                    f"{alert['Metric']}\n\n{alert['Message']}"
                )

            else:
                st.info(
                    f"INFO · {alert['Server']} · "
                    f"{alert['Message']}"
                )

        if st.button(
            "✓  Mark all as read",
            key="nexus_mark_all_read",
            use_container_width=False
        ):
            st.session_state.reviewed_alerts.update(alert_keys)
            st.rerun()

    else:
        st.success("All systems are currently within alert thresholds.")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown(f"""
<div class="hero">
 <div class="hero-sheen"></div>
 <div class="network-art" aria-hidden="true"><div class="hub">☁</div><i class="node n1"></i><i class="node n2"></i><i class="node n3"></i><i class="node n4"></i><i class="packet"></i></div>
 <div class="hero-content">
  <div class="eyebrow">✦ NEXT-GENERATION INFRASTRUCTURE OBSERVABILITY</div>
  <h1>NEXUS Cloud Intelligence</h1>
  <p>One command center for cloud performance, infrastructure health and cost visibility. Monitor your simulated fleet through a cleaner, faster and more immersive interface.</p>
  <div class="hero-meta"><span class="meta-chip">◉ DEMO ENVIRONMENT</span><span class="meta-chip">⌁ {len(filtered)} ACTIVE VIEW / {len(raw)} TOTAL NODES</span><span class="meta-chip">⏱ UPDATED {st.session_state.last_updated.strftime('%I:%M:%S %p')}</span></div>
 </div>
</div>
""",unsafe_allow_html=True)

# ---------- JAVASCRIPT-POWERED NETWORK MOTION ----------
# This is a self-contained canvas component. Streamlit isolates component HTML
# in an iframe, so the animation stays safe and does not interfere with widgets.
network_animation = r"""
<div class="flow-wrap">
  <div class="flow-head"><span class="live-dot"></span> NEXUS NETWORK ACTIVITY <span class="flow-note">SIMULATED DATA FLOW</span></div>
  <canvas id="nexus-flow" aria-label="Animated simulated cloud network"></canvas>
</div>
<style>
  *{box-sizing:border-box} body{margin:0;background:transparent;font-family:Arial,sans-serif;overflow:hidden}
  .flow-wrap{height:112px;padding:10px 14px;border:1px solid rgba(117,217,232,.16);border-radius:16px;background:linear-gradient(110deg,rgba(17,31,51,.68),rgba(24,29,53,.58));overflow:hidden}
  .flow-head{height:19px;color:#a9c6d9;font:700 9px Arial,sans-serif;letter-spacing:2px;display:flex;align-items:center;gap:8px}
  .live-dot{width:6px;height:6px;border-radius:50%;background:#70e0c0;box-shadow:0 0 10px #70e0c0}
  .flow-note{margin-left:auto;color:#778da9;font-weight:500;letter-spacing:1px}
  canvas{display:block;width:100%;height:72px}
</style>
<script>
(()=>{
 const canvas=document.getElementById('nexus-flow'); if(!canvas) return;
 const ctx=canvas.getContext('2d'); let w=0,h=0,raf=0;
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 const nodes=[.08,.25,.43,.62,.82,.96].map((x,i)=>({x,y:.25+(i%3)*.23,phase:i*.9}));
 const packets=Array.from({length:10},(_,i)=>({edge:i%5,t:(i/10),speed:.0018+(i%3)*.00045}));
 function resize(){const dpr=Math.min(window.devicePixelRatio||1,2);w=canvas.clientWidth;h=canvas.clientHeight;canvas.width=w*dpr;canvas.height=h*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
 function draw(time){ctx.clearRect(0,0,w,h);const pts=nodes.map(n=>({x:n.x*w,y:(n.y+Math.sin(time*.0007+n.phase)*.035)*h}));
  ctx.lineWidth=1; for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];ctx.strokeStyle='rgba(117,217,232,.22)';ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}
  pts.forEach((p,i)=>{const pulse=.55+.45*Math.sin(time*.002+i);ctx.beginPath();ctx.arc(p.x,p.y,3+pulse*1.5,0,Math.PI*2);ctx.fillStyle='rgba(117,217,232,.9)';ctx.shadowBlur=12;ctx.shadowColor='#75d9e8';ctx.fill();ctx.shadowBlur=0;});
  packets.forEach(p=>{p.t+=p.speed;if(p.t>1)p.t=0;const a=pts[p.edge],b=pts[p.edge+1],x=a.x+(b.x-a.x)*p.t,y=a.y+(b.y-a.y)*p.t;ctx.beginPath();ctx.arc(x,y,2.1,0,Math.PI*2);ctx.fillStyle='#e4fbff';ctx.shadowBlur=10;ctx.shadowColor='#75d9e8';ctx.fill();ctx.shadowBlur=0;});
  if(!reduced)raf=requestAnimationFrame(draw);
 }
 resize();window.addEventListener('resize',resize);if(reduced)draw(0);else raf=requestAnimationFrame(draw);
 window.addEventListener('pagehide',()=>cancelAnimationFrame(raf));
})();
</script>
"""
components.html(network_animation, height=124, scrolling=False)

# ---------- QUICK ACCESS LINKS ----------
st.markdown(
    "<div class='section-head'>Quick Access</div>",
    unsafe_allow_html=True
)

st.markdown("""
<div class="panel" style="margin-bottom:16px;">
    <div style="font-size:13px;font-weight:800;color:#eaf2fc;">
        External Resources
    </div>
    <div style="font-size:11px;color:#91a2bb;margin-top:5px;">
        Quickly access your cloud management tools and project repository.
    </div>
</div>
""", unsafe_allow_html=True)

link1, link2, link3 = st.columns(3, gap="medium")

with link1:
    st.link_button(
        "☁️  AWS Management Console",
        "https://console.aws.amazon.com/",
        use_container_width=True
    )

with link2:
    st.link_button(
        "📚  AWS Documentation",
        "https://docs.aws.amazon.com/",
        use_container_width=True
    )

with link3:
    st.link_button(
        "💻  NEXUS GitHub Repository",
        "https://github.com/akshitbradiya64-lab/cloud-",
        use_container_width=True
    )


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
st.markdown("""<div style="text-align:center;padding:15px 0 5px"><div class='eyebrow'>NEXUS CLOUD INTELLIGENCE</div><div style='color:#dbeafe;font-weight:800;margin-top:6px'>Cloud Resource Monitoring &amp; Cost Analytics Dashboard</div></div>""", unsafe_allow_html=True)
