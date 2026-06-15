import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AeroSense",
    page_icon="🍃",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&display=swap" rel="stylesheet">

<style>

html, body, [class*="css"]{
    font-family:'Orbitron', sans-serif;
}

.stApp{
    background: linear-gradient(135deg,#081120,#0B1020,#071A2E);
}

/* Hide Streamlit */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* SINGLE LINE TITLE */
.main-title{
    text-align:center;
    white-space:nowrap;
    overflow:hidden;
    font-size:34px;
    font-weight:800;
    color:white;

    text-shadow:
    0 0 10px #00E5FF,
    0 0 20px #00E5FF,
    0 0 40px #00E5FF;

    margin-bottom:25px;
}

/* Glass Cards */
.card{
    background:rgba(18,26,43,0.75);
    border:1px solid rgba(0,229,255,0.25);
    backdrop-filter:blur(14px);

    padding:18px;
    border-radius:20px;

    box-shadow:
    0 0 15px rgba(0,229,255,0.25),
    0 0 30px rgba(0,229,255,0.15);
}

/* Metric Cards */
.metric-card{
    background:rgba(18,26,43,0.85);

    border-radius:20px;

    padding:18px;

    text-align:center;

    border:1px solid rgba(0,229,255,0.3);

    box-shadow:
    0 0 15px rgba(0,229,255,0.2),
    inset 0 0 20px rgba(0,229,255,0.05);
}

.metric-title{
    color:#00E5FF;
    font-size:14px;
    font-weight:600;
}

.metric-value{
    color:white;
    font-size:30px;
    font-weight:800;
}

.good{
    color:#00FF88;
    text-shadow:0 0 10px #00FF88;
}

.moderate{
    color:#FFD54F;
    text-shadow:0 0 10px #FFD54F;
}

.poor{
    color:#FF7043;
    text-shadow:0 0 10px #FF7043;
}

.hazard{
    color:#FF1744;
    text-shadow:0 0 10px #FF1744;
}

.section{
    color:#00E5FF;
    font-size:22px;
    font-weight:700;
}

</style>
""", unsafe_allow_html=True)

# ---------------- DATA ---------------- #

df = pd.read_csv("data/air_quality_log.csv")

latest = df.iloc[-1]

aqi = latest["AQI"]
temp = latest["Temperature"]
humidity = latest["Humidity"]
status = latest["Status"]
alert = latest["Alert"]

# ---------------- STATUS COLOR ---------------- #

status_class = "good"

if status == "MODERATE":
    status_class = "moderate"

elif status == "POOR":
    status_class = "poor"

elif status == "HAZARDOUS":
    status_class = "hazard"

# ---------------- TITLE ---------------- #

st.markdown(
"""
<div class='main-title'>
🍃 AeroSense - IoT Air Quality & Pollution Monitoring Dashboard 📡
</div>
""",
unsafe_allow_html=True
)

# ---------------- METRICS ---------------- #

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown(
        f"""
        <div class='metric-card'>
        <div class='metric-title'>AQI LEVEL</div>
        <div class='metric-value'>{aqi}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        f"""
        <div class='metric-card'>
        <div class='metric-title'>TEMPERATURE</div>
        <div class='metric-value'>{temp}°C</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        f"""
        <div class='metric-card'>
        <div class='metric-title'>HUMIDITY</div>
        <div class='metric-value'>{humidity}%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c4:
    st.markdown(
        f"""
        <div class='metric-card'>
        <div class='metric-title'>AIR STATUS</div>
        <div class='metric-value {status_class}'>{status}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- ALERT ---------------- #

if alert == "YES":
    st.error("🚨 HAZARDOUS POLLUTION DETECTED")
else:
    st.success("✅ AIR QUALITY WITHIN ACCEPTABLE RANGE")

# ---------------- CHARTS ---------------- #

left,right = st.columns(2)

with left:

    fig1 = px.line(
        df,
        y="AQI",
        title="AQI TREND ANALYSIS"
    )

    fig1.update_layout(
        paper_bgcolor="#121A2B",
        plot_bgcolor="#121A2B",
        font_color="white"
    )

    st.plotly_chart(fig1,use_container_width=True)

with right:

    fig2 = px.line(
        df,
        y="Temperature",
        title="TEMPERATURE MONITORING"
    )

    fig2.update_layout(
        paper_bgcolor="#121A2B",
        plot_bgcolor="#121A2B",
        font_color="white"
    )

    st.plotly_chart(fig2,use_container_width=True)

# ---------------- HUMIDITY ---------------- #

fig3 = px.area(
    df,
    y="Humidity",
    title="HUMIDITY ANALYTICS"
)

fig3.update_layout(
    paper_bgcolor="#121A2B",
    plot_bgcolor="#121A2B",
    font_color="white"
)

st.plotly_chart(fig3,use_container_width=True)

# ---------------- GAUGE ---------------- #

fig4 = go.Figure(go.Indicator(
    mode="gauge+number",
    value=aqi,
    title={'text':"LIVE AQI"},
    gauge={
        'axis': {'range':[0,500]},
        'bar': {'color':"#00E5FF"},
        'steps':[
            {'range':[0,100],'color':"#00C853"},
            {'range':[100,200],'color':"#FFD54F"},
            {'range':[200,300],'color':"#FF7043"},
            {'range':[300,500],'color':"#FF1744"},
        ]
    }
))

fig4.update_layout(
    paper_bgcolor="#121A2B",
    font_color="white",
    height=350
)

st.plotly_chart(fig4,use_container_width=True)

# ---------------- TABLE ---------------- #

st.markdown(
"<p class='section'>📊 SENSOR DATA LOGS</p>",
unsafe_allow_html=True
)

st.dataframe(
    df.tail(20),
    use_container_width=True
)