import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Academic Journey Tracker", layout="wide")

st.title("🎓 Multi-Semester Performance Portal")
st.markdown("Enter your marks for each semester. The Trendline will update automatically.")

# 1. SIDEBAR CONFIGURATION
st.sidebar.header("User Settings")
path = st.sidebar.radio("Select your Path:", ["Regular (Sem 1, 2, 3)", "DSE (Diploma 5, 6, Sem 3)"])

if path == "Regular (Sem 1, 2, 3)":
    sem_names = ["Semester 1", "Semester 2", "Semester 3"]
else:
    sem_names = ["Diploma Sem 5", "Diploma Sem 6", "Semester 3"]

# 2. DATA SETUP
# Pre-filled subjects for Semester 3
sem3_subs = [
    'Maths for Comp. Eng.', 
    'Discrete Structures', 
    'Analysis of Algorithm', 
    'Comp. Org & Arch', 
    'Cyber Security'
]

# Generic placeholders for other semesters
generic_subs = ['Subject 1', 'Subject 2', 'Subject 3', 'Subject 4', 'Subject 5']

# 3. INPUT SECTION (3 TABLES)
st.subheader("📝 Step 1: Input Marks (IA + ESE = Total)")
col1, col2, col3 = st.columns(3)

with col1:
    st.info(f"📍 {sem_names[0]}")
    df1 = st.data_editor(
        pd.DataFrame({'Subject': generic_subs, 'Total': [0]*5}), 
        key="t1", hide_index=True, use_container_width=True
    )
    avg1 = df1['Total'].mean()

with col2:
    st.info(f"📍 {sem_names[1]}")
    df2 = st.data_editor(
        pd.DataFrame({'Subject': generic_subs, 'Total': [0]*5}), 
        key="t2", hide_index=True, use_container_width=True
    )
    avg2 = df2['Total'].mean()

with col3:
    st.success(f"📍 {sem_names[2]}")
    df3 = st.data_editor(
        pd.DataFrame({'Subject': sem3_subs, 'Total': [0]*5}), 
        key="t3", hide_index=True, use_container_width=True
    )
    avg3 = df3['Total'].mean()

# 4. TRENDLINE VISUALIZATION
st.markdown("---")
st.subheader("📈 Step 2: Progress Trendline")

trend_df = pd.DataFrame({
    'Semester': sem_names,
    'Average Marks': [avg1, avg2, avg3]
})

fig = px.line(
    trend_df, 
    x='Semester', 
    y='Average Marks', 
    markers=True, 
    text=trend_df['Average Marks'].round(2),
    title="Overall Performance Growth"
)

# Professional styling
fig.update_traces(line_color='#1f77b4', line_width=4, marker_size=12)
fig.update_layout(yaxis_range=[0, 100], hovermode="x")

st.plotly_chart(fig, use_container_width=True)

# 5. FOOTER INSIGHT
if avg3 > avg2 and avg2 != 0:
    st.balloons()
    st.success(f"Excellent! Your average increased by {round(avg3 - avg2, 2)} points this semester!")

st.markdown("---")
st.subheader("📥 Export Your Results")

# Combine all data into one DataFrame for the download
full_report = pd.concat([df1, df2, df3], keys=sem_names, names=['Semester', 'Row ID']).reset_index()
# Remove the Row ID column to keep it clean
full_report = full_report.drop(columns=['Row ID'])

# Create a columns for the button to sit in
down_col = st.columns(1)[0]

csv = full_report.to_csv(index=False).encode('utf-8')

down_col.download_button(
    label="Download Full Academic Report (CSV)",
    data=csv,
    file_name='my_academic_results.csv',
    mime='text/csv',
)