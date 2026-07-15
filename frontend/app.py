import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Cyber Threat Intelligence Analyzer",
    layout="wide"
)

# ---------------- LOAD FILES ----------------
df = pd.read_csv("final_clustered_output.csv")

model = joblib.load("../models/kmeans_threat_model.pkl")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Poppins:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    background-color: #07111f;
    color: white;
}

/* Main App */
.stApp {
    background: linear-gradient(to bottom right, #040b16, #071827, #020817);
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 62px;
    color: #f8f8f8;
    font-family: 'Cinzel', serif;
    font-weight: bold;
    letter-spacing: 2px;
    margin-top: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #fbbf24;
    font-size: 24px;
    font-family: 'Cinzel', serif;
    margin-bottom: 25px;
}

/* Section Heading */
.section-title {
    text-align: center;
    color: #fbbf24;
    font-size: 36px;
    font-family: 'Cinzel', serif;
    margin-top: 25px;
    margin-bottom: 20px;
    border: 1px solid #fbbf24;
    border-radius: 12px;
    padding: 10px;
    background-color: rgba(15,23,42,0.7);
}

/* Metric Cards */
.metric-box {
    background: linear-gradient(to right, #071827, #0f172a);
    border: 1px solid #1e40af;
    padding: 25px;
    border-radius: 14px;
    text-align: center;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.5);
}

.metric-title {
    color: #9ca3af;
    font-size: 20px;
    font-weight: bold;
}

.metric-value {
    color: #38bdf8;
    font-size: 42px;
    font-weight: bold;
}

/* Chart Box */
.chart-box {
    background: rgba(10,20,35,0.95);
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #334155;
    margin-bottom: 20px;
}

/* Table */
[data-testid="stDataFrame"] {
    background-color: #071827;
    border-radius: 10px;
    border: 1px solid #334155;
}

/* Search Box */
.stTextInput input {
    background-color: #0f172a;
    color: white;
    border-radius: 10px;
    border: 1px solid #fbbf24;
    padding: 10px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #081120;
    border-right: 1px solid #fbbf24;
}

/* Sidebar Title */
.sidebar-title {
    text-align: center;
    font-size: 38px;
    color: #fbbf24;
    font-family: 'Cinzel', serif;
    margin-top: 20px;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown(
    "<div class='sidebar-title'>Threat Filters</div>",
    unsafe_allow_html=True
)

severity_filter = st.sidebar.multiselect(
    "Select Severity",
    options=df["severity"].unique(),
    default=df["severity"].unique()
)

filtered_df = df[df["severity"].isin(severity_filter)]

# ---------------- HEADER ----------------
st.markdown(
    "<div class='main-title'>Cyber Threat Intelligence Analyzer</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Cybersecurity Threat Detection using Big Data Analytics and Machine Learning</div>",
    unsafe_allow_html=True
)

# ---------------- OVERVIEW ----------------
st.markdown(
    "<div class='section-title'>Threat Intelligence Overview</div>",
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Total Threats</div>
        <div class='metric-value'>{len(filtered_df)}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Threat Types</div>
        <div class='metric-value'>{filtered_df['threat_type'].nunique()}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Clusters</div>
        <div class='metric-value'>{filtered_df['cluster'].nunique()}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    critical_count = len(filtered_df[filtered_df['severity'] == 'critical'])

    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Critical Threats</div>
        <div class='metric-value'>{critical_count}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- CHARTS ----------------
st.markdown(
    "<div class='section-title'>Threat Analytics</div>",
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

# -------- TOP THREATS --------
with col1:

    st.markdown("<div class='chart-box'>", unsafe_allow_html=True)

    top_threats = filtered_df['threat_type'].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(7,4))

    ax.bar(
        top_threats.index,
        top_threats.values,
        color="#b91c1c"
    )

    fig.patch.set_facecolor('#071827')
    ax.set_facecolor('#071827')

    ax.set_title(
        "Top Detected Threats",
        color='white',
        fontsize=18,
        fontweight='bold'
    )

    ax.set_xlabel("Threat Type", color='white')
    ax.set_ylabel("Count", color='white')

    ax.tick_params(colors='white')

    plt.xticks(rotation=35, ha='right', fontsize=7)

    st.pyplot(fig)

    st.markdown("</div>", unsafe_allow_html=True)

# -------- PIE CHART --------
with col2:

    st.markdown("<div class='chart-box'>", unsafe_allow_html=True)

    severity_counts = filtered_df['severity'].value_counts()

    fig2, ax2 = plt.subplots(figsize=(6,6))

    colors = ['#2563eb', '#f59e0b', '#dc2626', '#16a34a']

    ax2.pie(
        severity_counts.values,
        labels=severity_counts.index,
        autopct='%1.1f%%',
        colors=colors,
        textprops={'color':'white'}
    )

    ax2.set_title(
        "Threat Severity Distribution",
        color='white',
        fontsize=18,
        fontweight='bold'
    )

    fig2.patch.set_facecolor('#071827')

    st.pyplot(fig2)

    st.markdown("</div>", unsafe_allow_html=True)

# -------- CLUSTER CHART --------
with col3:

    st.markdown("<div class='chart-box'>", unsafe_allow_html=True)

    cluster_counts = filtered_df['cluster'].value_counts()

    fig3, ax3 = plt.subplots(figsize=(7,4))

    ax3.bar(
        cluster_counts.index.astype(str),
        cluster_counts.values,
        color="#1d4ed8"
    )

    fig3.patch.set_facecolor('#071827')
    ax3.set_facecolor('#071827')

    ax3.set_title(
        "ML Threat Clusters",
        color='white',
        fontsize=18,
        fontweight='bold'
    )

    ax3.set_xlabel("Cluster", color='white')
    ax3.set_ylabel("Threat Count", color='white')

    ax3.tick_params(colors='white')

    st.pyplot(fig3)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- TABLES ----------------
col4, col5 = st.columns(2)

# -------- RECORDS --------
with col4:

    st.markdown(
        "<div class='section-title'>Threat Cluster Records</div>",
        unsafe_allow_html=True
    )

    st.dataframe(
        filtered_df[['threat_type', 'severity', 'cluster']].head(15),
        use_container_width=True
    )

# -------- SEARCH --------
with col5:

    st.markdown(
        "<div class='section-title'>Search Threat Intelligence</div>",
        unsafe_allow_html=True
    )

    search = st.text_input("Enter Threat Name")

    if search:

        search_df = filtered_df[
            filtered_df['threat_type'].str.contains(search, case=False)
        ]

        st.dataframe(search_df.head(10), use_container_width=True)

# ---------------- INSIGHTS ----------------
st.markdown(
    "<div class='section-title'>Security Insights</div>",
    unsafe_allow_html=True
)

c6, c7, c8 = st.columns(3)

with c6:

    top_threat = filtered_df['threat_type'].value_counts().idxmax()

    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Most Frequent Threat</div>
        <div class='metric-value' style='font-size:28px'>
            {top_threat}
        </div>
    </div>
    """, unsafe_allow_html=True)

with c7:

    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>ML Model</div>
        <div class='metric-value' style='font-size:28px'>
            KMeans Clustering
        </div>
    </div>
    """, unsafe_allow_html=True)

with c8:

    st.markdown(f"""
    <div class='metric-box'>
        <div class='metric-title'>Analysis Summary</div>
        <div class='metric-value' style='font-size:24px'>
            {len(filtered_df)} Threats Analyzed
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<br>
<hr style='border:1px solid #334155'>

<center>
<h4 style='color:#9ca3af'>
Built using Hadoop • Spark • KMeans Clustering • Streamlit
</h4>
</center>
""", unsafe_allow_html=True)
