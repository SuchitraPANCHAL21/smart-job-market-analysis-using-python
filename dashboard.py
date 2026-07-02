import streamlit as st
import pandas as pd
import plotly.express as px
import time
import random
# ------------------ PAGE CONFIG ------------------
st.set_page_config(layout="wide")
# ---------------------------
# AI LOADER
# ---------------------------
messages = [
    "🤖 Initializing AI engine...",
    "📊 Analyzing job data...",
    "🧠 Finding hidden patterns...",
    "📈 Building insights...",
    "🌍 Mapping job locations...",
    "💼 Matching skills with roles...",
    "⚡ Optimizing dashboard...",
    "🔍 Finalizing results...",
    "🚀 Almost ready..."
]

progress_bar = st.progress(0)
status_text = st.empty()

for i in range(100):
    progress_bar.progress(i + 1)

    # Change message every few steps
    if i % 10 == 0:
        status_text.text(random.choice(messages))

    time.sleep(0.03)

progress_bar.empty()
status_text.text("✅ Dashboard Ready!")
time.sleep(1)
status_text.empty()

# ------------------ LOAD DATA ------------------
df = pd.read_csv("job_dataset_large.csv")
df.columns = df.columns.str.strip().str.lower()

# ------------------ CSS (MAIN UI DESIGN) ------------------
st.markdown("""
<style>

/* Background */
body {
    background-color: #f5f1e8;
    font-family: 'Poppins', sans-serif;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0f0f0f;
    color: white;
    padding-top: 30px;
}

/* Cards */
.card {
    padding: 20px;
    border-radius: 20px;
    color: black;
    box-shadow: 0px 6px 20px rgba(0,0,0,0.1);
}

/* Pastel Colors */
.yellow { background-color: #f6d776; }
.pink   { background-color: #e7b0c4; }
.green  { background-color: #c9d7a4; }
.blue   { background-color: #b7c9e2; }

/* Title */
.title {
    font-size: 36px;
    font-weight: 700;
    color: #222;
}

/* Subtext */
.sub {
    color: gray;
}

/* Remove padding top */
.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ------------------ SIDEBAR ------------------
st.sidebar.markdown("## 📊 Dashboard")
st.sidebar.markdown("💼 Jobs")
st.sidebar.markdown("📍 Locations")
st.sidebar.markdown("🛠 Skills")
st.sidebar.markdown("⚙ Settings")

# ------------------ HEADER ------------------
st.markdown('<div class="title">👋 Hello ,</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Here’s your job market insights today 🚀</div>', unsafe_allow_html=True)

st.write("")

# ------------------ KPI CARDS ------------------
col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="card yellow">
        💼 Jobs<br><h2>{len(df)}</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    avg_salary = int(df['salary_inr'].mean()) if 'salary_inr' in df.columns else 0
    st.markdown(f"""
    <div class="card pink">
        📊 Avg Salary<br><h2>{avg_salary}</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card green">
        📍 Locations<br><h2>{df['location'].nunique()}</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="card blue">
        🛠 Skills<br><h2>{df['skill'].nunique()}</h2>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ------------------ FILTERS ------------------
st.markdown("### 🔍 Filters")

f1, f2, f3 = st.columns(3)

with f1:
    job = st.selectbox("💼 Job", df['job_title'].unique())

with f2:
    loc = st.selectbox("📍 Location", df['location'].unique())

with f3:
    skill = st.selectbox("🛠 Skill", df['skill'].unique())

# Apply filter
filtered = df[
    (df['job_title'] == job) &
    (df['location'] == loc) &
    (df['skill'] == skill)
]

# ------------------ MAIN + SIDE LAYOUT ------------------
main, side = st.columns([3,1])

# ------------------ LINE CHART ------------------
st.markdown("### 📈 Salary Trend")

fig = px.line(
    filtered,
    x="experience_level",
    y="salary_inr",
    markers=True
)

fig.update_traces(
    line=dict(width=4),
    marker=dict(size=8)
)

fig.update_layout(
    plot_bgcolor="#10100f",
    paper_bgcolor="#131313",
    font=dict(color="#222", size=14),
    xaxis_title="Experience Level",
    yaxis_title="Salary (INR)",
    title=None
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("### 🛠 Skill Demand Trend")

skill_df = df['skill'].value_counts().reset_index()
skill_df.columns = ['skill', 'count']

fig2 = px.line(
    skill_df,
    x="skill",
    y="count",
    markers=True
)

fig2.update_traces(line=dict(width=3))

fig2.update_layout(
    plot_bgcolor="#070606",
    paper_bgcolor="#171616",
    font=dict(color="#222"),
    xaxis_title="Skills",
    yaxis_title="Demand"
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("### 📍 Location Demand")

loc_df = df['location'].value_counts().reset_index()
loc_df.columns = ['location', 'count']

fig3 = px.line(
    loc_df,
    x="location",
    y="count",
    markers=True
)

fig3.update_layout(
    plot_bgcolor="#0e0e0d",
    paper_bgcolor="#0c0c0c",
    font=dict(color="#222"),
    xaxis_title="Location",
    yaxis_title="Jobs"
)

st.plotly_chart(fig3, use_container_width=True)

st.markdown("### 💼 Job Roles Demand")

job_df = df['job_title'].value_counts().reset_index()
job_df.columns = ['job_title', 'count']

fig4 = px.line(
    job_df,
    x="job_title",
    y="count",
    markers=True
)

fig4.update_layout(
    plot_bgcolor="#100F0F",
    paper_bgcolor="#0d0d0c",
    font=dict(color="#222"),
    xaxis_title="Job Title",
    yaxis_title="Count"
)

st.plotly_chart(fig4, use_container_width=True)

# ------------------ SIDE PANEL ------------------
with side:
    st.markdown("""
    <div class="card pink">
        📅 Today Insights<br><br>
        🔹 Jobs Available<br>
        🔹 High Salary Roles<br>
        🔹 Trending Skills
    </div>
    """, unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown("---")
st.markdown("<center>Created by suchithra 🌻</center>", unsafe_allow_html=True)