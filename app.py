import random
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="NEXUS | Cloud Intelligence", page_icon="☁️", layout="wide", initial_sidebar_state="expanded")

# ---------- ADVANCED MOTION / VISUAL SYSTEM ----------
st.markdown(r""")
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
 filter:blur(36px);animation:ambientDrift 26s ease-in-out infinite alternate;
}
.stApp:after{
 content:"";position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.10;
 background-image:linear-gradient(rgba(190,205,228,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(190,205,228,.08) 1px,transparent 1px);
 background-size:64px 64px;
 mask-image:linear-gradient(to bottom,black,transparent 72%);
}
@keyframes ambientDrift{0%{transform:translate3d(-1%,0,0) scale(1)}100%{transform:translate3d(2%,1%,0) scale(1.08)}}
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
 position:relative;overflow:hidden;padding:38px 40px 34px;
 border:1px solid var(--line-strong);border-radius:25px;
 background:linear-gradient(118deg,rgba(25,42,65,.92),rgba(31,34,61,.82) 58%,rgba(19,48,55,.82));
 box-shadow:0 20px 60px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.055);
 animation:softRise .75s ease both;
}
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
 position:relative;overflow:hidden;min-height:136px;padding:20px 21px;}
