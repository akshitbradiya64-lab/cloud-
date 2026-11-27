
import random
from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_autorefresh import st_autorefresh


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="NEXUS | Cloud Intelligence",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# PREMIUM UI STYLING
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, rgba(0,220,255,.12), transparent 35%),
        radial-gradient(ellipse at 95% 10%, rgba(139,92,246,.14), transparent 35%),
        linear-gradient(135deg,#080d1b,#10182b 55%,#0b1220);
    color: #edf4ff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101a30,#0a1020);
    border-right: 1px solid rgba(255,255,255,.08);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1,h2,h3 {
    color: #f3f7ff !important;
    font-weight: 800 !important;
}

p,label {
    color: #a9b8d0;
}

.hero {
    padding: 30px;
    border-radius: 22px;
    background: linear-gradient(
        120deg,
        rgba(20,184,255,.14),
        rgba(139,92,246,.13),
        rgba(16,185,129,.08)
    );
    border: 1px solid rgba(255,255,255,.13);
    box-shadow: 0 15px 50px rgba(0,0,0,.2);
    margin-bottom: 24px;
    animation: fadeIn .8s ease;
}

.hero h1 {
    font-size: 35px;
    background: linear-gradient(90deg,#fff,#66e5ff,#b99aff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    font-size: 14px;
    margin-bottom: 0;
}

.metric-card {
    background: linear-gradient(
        145deg,
        rgba(255,255,255,.09),
        rgba(255,255,255,.025)
    );
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 18px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 10px 30px rgba(0,0,0,.16);
    transition: all .3s ease;
    animation: fadeIn .7s ease;
}

.metric-card:hover {
    transform: translateY(-5px);
    border-color: rgba(56,189,248,.55);
    box-shadow: 0 15px 35px rgba(14,165,233,.12);
}

.metric-label {
    color: #9aacc7;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #fff;
    font-size: 29px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-icon {
    font-size: 22px;
    float: right;
}

.section-title {
    font-size: 19px;
    font-weight: 750;
    color: #e9f4ff;
    margin-top: 25px;
    margin-bottom: 14px;
}

.stButton > button {
    border-radius: 10px;
    border: 1px solid rgba(56,189,248,.35);
    background: linear-gradient(90deg,#0891b2,#6366f1);
    color: white;
    font-weight: 700;
    transition: .25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    border-color: #67e8f9;
    box-shadow: 0 5px 20px rgba(34,211,238,.2);
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,.1);
    border-radius: 14px;
    overflow: hidden;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# SERVER INVENTORY - DEMO DATA
# ==========================================================

SERVERS = [
    {
        "Server": "EC2-Web-01",
        "Region": "us-east-1",
        "Type": "t3.medium",
        "Storage (GB)": 120,
        "Monthly Cost ($)": 35
    },
    {
        "Server": "EC2-DB-01",
        "Region": "us-east-1",
        "Type": "t3.large",
        "Storage (GB)": 250,
        "Monthly Cost ($)": 65
    },
    {
        "Server": "EC2-App-01",
        "Region": "ap-south-1",
        "Type": "t3.medium",
        "Storage (GB)": 180,
        "Monthly Cost ($)": 40
    },
    {
        "Server": "EC2-Backup-01",
        "Region": "ap-south-1",
        "Type": "t3.small",
        "Storage (GB)": 100,
        "Monthly Cost ($)": 20
    },
    {
        "Server": "EC2-Analytics-01",
        "Region": "eu-west-1",
        "Type": "m5.large",
        "Storage (GB)": 300,
        "Monthly Cost ($)": 85
    },
    {
        "Server": "EC2-Production-01",
        "Region": "eu-west-1",
        "Type": "m5.xlarge",
        "Storage (GB)": 500,
        "Monthly Cost ($)": 130
    }
]


# ==========================================================
# GENERATE RESOURCE READINGS
# ==========================================================

def generate_readings():

    records = []

    for server in SERVERS:

        cpu = round(random.uniform(15, 95), 1)
        memory = round(random.uniform(20, 95), 1)

        # Health score based on resource utilization
        health = round(
            max(0, 100 - (cpu * 0.40) - (memory * 0.45)),
            1
        )

        if health >= 75:
            status = "Healthy"
        elif health >= 50:
            status = "Warning"
        else:
            status = "Critical"

        records.append({
            **server,
            "CPU Usage (%)": cpu,
            "Memory Usage (%)": memory,
            "Health Score": health,
            "Status": status
        })

    return pd.DataFrame(records)


# ==========================================================
# SESSION STATE
# ==========================================================

if "cloud_data" not in st.session_state:
    st.session_state.cloud_data = generate_readings()

if "history" not in st.session_state:
    st.session_state.history = []

if "last_updated" not in st.session_state:
    st.session_state.last_updated = datetime.now()

if "last_refresh_count" not in st.session_state:
    st.session_state.last_refresh_count = 0


# ==========================================================
# REFRESH FUNCTION
# ==========================================================

def refresh_data():

    st.session_state.cloud_data = generate_readings()
    st.session_state.last_updated = datetime.now()

    now = datetime.now()

    for _, row in st.session_state.cloud_data.iterrows():

        st.session_state.history.append({
            "Timestamp": now,
            "Server": row["Server"],
            "CPU Usage (%)": row["CPU Usage (%)"],
            "Memory Usage (%)": row["Memory Usage (%)"]
        })

    # Retain latest 500 historical readings
    st.session_state.history = st.session_state.history[-500:]


# Record initial readings
if not st.session_state.history:
    refresh_data()


# ==========================================================
# SIDEBAR CONTROLS
# ==========================================================

with st.sidebar:

    st.markdown("## ☁️ NEXUS")
    st.caption("CLOUD INTELLIGENCE PLATFORM")

    st.divider()

    st.markdown("### ⚙️ Controls")

    auto_refresh = st.toggle(
        "Automatic refresh",
        value=False
    )

    refresh_interval = st.selectbox(
        "Refresh interval",
        [10, 15, 30, 60],
        index=1
    )

    if auto_refresh:

        refresh_count = st_autorefresh(
            interval=refresh_interval * 1000,
            key="nexus_refresh"
        )

        if refresh_count != st.session_state.last_refresh_count:

            st.session_state.last_refresh_count = refresh_count
            refresh_data()
            st.rerun()

    if st.button("🔄 Refresh Now", width="stretch"):

        refresh_data()
        st.rerun()

    st.divider()

    st.markdown("### 🔎 Server Filters")

    search = st.text_input(
        "Search server",
        placeholder="Enter server name..."
    )

    regions = sorted(
        st.session_state.cloud_data["Region"].unique()
    )

    selected_regions = st.multiselect(
        "Select regions",
        regions,
        default=regions
    )

    st.divider()

    st.markdown("### ☁️ Cloud Provider")

    st.info("DEMO MODE · AWS integration pending")

    st.caption("Developed by Akshit Bradiya")
    st.caption("Cloud Computing Project")


# ==========================================================
# FILTER DATA
# ==========================================================

df = st.session_state.cloud_data.copy()

filtered_df = df[
    df["Region"].isin(selected_regions)
]

if search:

    filtered_df = filtered_df[
        filtered_df["Server"].str.contains(
            search,
            case=False,
            na=False
        )
    ]


# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown("""
<div class="hero">
    <h1>☁️ NEXUS Cloud Intelligence</h1>
    <p>
        Unified infrastructure monitoring · Resource analytics ·
        Cloud cost intelligence
    </p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "DEMO ENVIRONMENT · LAST UPDATED: "
    + st.session_state.last_updated.strftime(
        "%d %b %Y, %I:%M:%S %p"
    )
)


# ==========================================================
# DASHBOARD METRICS
# ==========================================================

st.markdown(
    '<div class="section-title">📊 Infrastructure Overview</div>',
    unsafe_allow_html=True
)

total_servers = len(filtered_df)

average_cpu = (
    filtered_df["CPU Usage (%)"].mean()
    if total_servers else 0
)

average_memory = (
    filtered_df["Memory Usage (%)"].mean()
    if total_servers else 0
)

total_cost = filtered_df["Monthly Cost ($)"].sum()

average_health = (
    filtered_df["Health Score"].mean()
    if total_servers else 0
)

healthy_count = len(
    filtered_df[filtered_df["Status"] == "Healthy"]
)

critical_count = len(
    filtered_df[filtered_df["Status"] == "Critical"]
)

metrics = [
    ("TOTAL SERVERS", f"{total_servers}", "🖥️"),
    ("AVERAGE CPU", f"{average_cpu:.1f}%", "⚡"),
    ("AVERAGE MEMORY", f"{average_memory:.1f}%", "💾"),
    ("MONTHLY COST", f"${total_cost:,.2f}", "💰")
]

cols = st.columns(4)

for col, (label, value, emoji) in zip(cols, metrics):

    with col:

        st.markdown(f"""
        <div class="metric-card">
            <span class="metric-icon">{emoji}</span>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================================
# SERVER HEALTH OVERVIEW
# ==========================================================

st.markdown(
    '<div class="section-title">❤️ Server Health</div>',
    unsafe_allow_html=True
)

health_col1, health_col2, health_col3 = st.columns(3)

health_col1.metric(
    "Average Health Score",
    f"{average_health:.1f}/100"
)

health_col2.metric(
    "Healthy Servers",
    healthy_count
)

health_col3.metric(
    "Critical Servers",
    critical_count
)


# ==========================================================
# RESOURCE MONITORING CHARTS
# ==========================================================

st.markdown(
    '<div class="section-title">📈 Resource Analytics</div>',
    unsafe_allow_html=True
)

if total_servers:

    col1, col2 = st.columns(2)

    with col1:

        cpu_fig = px.bar(
            filtered_df,
            x="Server",
            y="CPU Usage (%)",
            color="CPU Usage (%)",
            color_continuous_scale=[
                "#22c55e", "#facc15", "#ef4444"
            ],
            title="CPU Utilization",
            range_y=[0, 100]
        )

        cpu_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#dbeafe",
            margin=dict(l=15, r=15, t=55, b=15),
            coloraxis_showscale=False
        )

        st.plotly_chart(cpu_fig, width="stretch")

    with col2:

        memory_fig = px.bar(
            filtered_df,
            x="Server",
            y="Memory Usage (%)",
            color="Memory Usage (%)",
            color_continuous_scale=[
                "#38bdf8", "#818cf8", "#c084fc"
            ],
            title="Memory Utilization",
            range_y=[0, 100]
        )

        memory_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#dbeafe",
            margin=dict(l=15, r=15, t=55, b=15),
            coloraxis_showscale=False
        )

        st.plotly_chart(memory_fig, width="stretch")

else:

    st.info("No servers match your filters.")


# ==========================================================
# HISTORICAL MONITORING
# ==========================================================

st.markdown(
    '<div class="section-title">🕒 Historical Monitoring</div>',
    unsafe_allow_html=True
)

history_df = pd.DataFrame(st.session_state.history)

if not history_df.empty and total_servers:

    history_filtered = history_df[
        history_df["Server"].isin(filtered_df["Server"])
    ]

    history_col1, history_col2 = st.columns(2)

    with history_col1:

        historical_cpu = px.line(
            history_filtered,
            x="Timestamp",
            y="CPU Usage (%)",
            color="Server",
            markers=True,
            title="Historical CPU Performance"
        )

        historical_cpu.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(historical_cpu, width="stretch")

    with history_col2:

        historical_memory = px.line(
            history_filtered,
            x="Timestamp",
            y="Memory Usage (%)",
            color="Server",
            markers=True,
            title="Historical Memory Performance"
        )

        historical_memory.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(historical_memory, width="stretch")

    st.caption(
        "Historical readings are retained in the current application session."
    )

else:

    st.info("Historical data will appear when server readings are available.")


# ==========================================================
# CLOUD COST ANALYTICS
# ==========================================================

st.markdown(
    '<div class="section-title">💰 Cloud Cost Intelligence</div>',
    unsafe_allow_html=True
)

if total_servers:

    cost_col1, cost_col2 = st.columns(2)

    with cost_col1:

        cost_fig = px.pie(
            filtered_df,
            names="Server",
            values="Monthly Cost ($)",
            hole=0.65,
            title="Monthly Cost Distribution"
        )

        cost_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            legend_title_text="Servers"
        )

        st.plotly_chart(cost_fig, width="stretch")

    with cost_col2:

        cost_bar = px.bar(
            filtered_df,
            x="Server",
            y="Monthly Cost ($)",
            color="Monthly Cost ($)",
            color_continuous_scale=["#06b6d4", "#8b5cf6"],
            title="Monthly Server Expenses"
        )

        cost_bar.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(cost_bar, width="stretch")


# ==========================================================
# SERVER HEALTH REPORT
# ==========================================================

st.markdown(
    '<div class="section-title">🛡️ Server Health Report</div>',
    unsafe_allow_html=True
)

if total_servers:

    health_display = filtered_df[
        [
            "Server",
            "Region",
            "CPU Usage (%)",
            "Memory Usage (%)",
            "Health Score",
            "Status"
        ]
    ].copy()

    st.dataframe(
        health_display,
        width="stretch",
        hide_index=True
    )

    for _, server in filtered_df.iterrows():

        with st.expander(
            f"🖥️ {server['Server']} · {server['Status']}"
        ):

            a, b, c = st.columns(3)

            a.metric(
                "CPU",
                f"{server['CPU Usage (%)']}%"
            )

            b.metric(
                "Memory",
                f"{server['Memory Usage (%)']}%"
            )

            c.metric(
                "Health",
                f"{server['Health Score']}/100"
            )

            if server["Status"] == "Critical":

                st.error(
                    "High resource usage. Investigate this server."
                )

            elif server["Status"] == "Warning":

                st.warning(
                    "Monitor resource utilization closely."
                )

            else:

                st.success(
                    "Server resource levels are healthy."
                )

else:

    st.info("No server records available.")


# ==========================================================
# CLOUD SERVER INVENTORY
# ==========================================================

st.markdown(
    '<div class="section-title">🖥️ Cloud Server Inventory</div>',
    unsafe_allow_html=True
)

if total_servers:

    inventory = filtered_df[
        [
            "Server",
            "Region",
            "Type",
            "Storage (GB)",
            "CPU Usage (%)",
            "Memory Usage (%)",
            "Monthly Cost ($)"
        ]
    ]

    st.dataframe(
        inventory,
        width="stretch",
        hide_index=True
    )


# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

st.markdown(
    '<div class="section-title">📥 Export Reports</div>',
    unsafe_allow_html=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Cloud Monitoring Report",
    data=csv_data,
    file_name="nexus_cloud_monitoring_report.csv",
    mime="text/csv",
    width="stretch"
)


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:20px;">
    <h3 style="color:#67e8f9;">
        NEXUS CLOUD INTELLIGENCE
    </h3>
    <p>Designed & Developed by Akshit Bradiya</p>
    <p style="font-size:12px;color:#8496b5;">
        Cloud Resource Monitoring & Cost Management System
        · Demo Version
    </p>
</div>
""", unsafe_allow_html=True)
