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
