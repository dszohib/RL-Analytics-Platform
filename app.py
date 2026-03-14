import streamlit as st
import plotly.express as px

from src.load_data import load_openrl_dataset
from src.preprocess import preprocess
from src.analysis import compute_metrics

st.set_page_config(
    page_title="STEM Reasoning Dataset Intelligence",
    layout="wide"
)

st.title("STEM Reasoning Dataset Intelligence Platform")

st.write(
"""
Interactive analytics platform for the Open-RL STEM reasoning dataset.
"""
)

# Load dataset
df = load_openrl_dataset()
df = preprocess(df)

metrics = compute_metrics(df)

# KPI section
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Problems", metrics["total_problems"])
col2.metric("Domains", metrics["domains"])
col3.metric("Sub Domains", metrics["subdomains"])
col4.metric("Avg Question Length", metrics["avg_question_length"])

st.divider()

# Domain distribution
st.subheader("Problem Distribution by Domain")

fig = px.histogram(
    df,
    x="domain",
    title="STEM Domain Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# Sub-domain distribution
st.subheader("Sub-Domain Analysis")

fig2 = px.histogram(
    df,
    x="sub_domain",
    title="Sub-Domain Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Question length analysis
st.subheader("Question Complexity Analysis")

fig3 = px.histogram(
    df,
    x="question_length",
    title="Question Length Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Question explorer
st.subheader("STEM Question Explorer")

domain_filter = st.selectbox(
    "Select Domain",
    df["domain"].unique()
)

filtered = df[df["domain"] == domain_filter]

row = filtered.sample(1).iloc[0]

st.markdown("### Question")

st.write(row["question"])

st.markdown("### Answer")

st.success(row["answer"])