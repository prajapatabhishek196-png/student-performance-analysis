import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Student Performance Analyzer", page_icon="📊", layout="wide")
st.title("Student Performance Analysis System")
st.write("Explore student marks, attendance, and study hours using a sample dataset.")

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

uploaded = st.file_uploader("Upload a CSV file (optional)", type=["csv"])
if uploaded:
    df = load_data(uploaded)
else:
    df = pd.read_csv("data/student_performance.csv")

required = {"Student", "Math", "Science", "English", "Attendance", "Study_Hours"}
if not required.issubset(df.columns):
    st.error("CSV must contain: " + ", ".join(sorted(required)))
    st.stop()

subjects = ["Math", "Science", "English"]
df["Average"] = df[subjects].mean(axis=1).round(2)

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(df))
c2.metric("Class average", f"{df['Average'].mean():.1f}%")
c3.metric("Average attendance", f"{df['Attendance'].mean():.1f}%")

st.subheader("Student records")
st.dataframe(df, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Average marks by subject")
    fig, ax = plt.subplots()
    df[subjects].mean().plot(kind="bar", ax=ax)
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    plt.close(fig)
with right:
    st.subheader("Attendance distribution")
    fig, ax = plt.subplots()
    ax.hist(df["Attendance"], bins=8)
    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Number of students")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Study hours vs average marks")
fig, ax = plt.subplots()
ax.scatter(df["Study_Hours"], df["Average"])
ax.set_xlabel("Study hours per day")
ax.set_ylabel("Average marks")
st.pyplot(fig)
plt.close(fig)

st.caption("The included records are illustrative sample data, not real student survey results.")
