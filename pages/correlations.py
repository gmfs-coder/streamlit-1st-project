import streamlit as st
import pandas as pd 
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
from numpy.random import default_rng as rng
from PIL import Image

st.set_page_config(layout='wide')

#--------------------------------------------------------
student_attendance_df = pd.read_csv('./src/data/students_attendance.csv')
students_gpa_df = pd.read_csv('./src/data/students_gpa.csv')
students_att_copy_df = student_attendance_df.copy()
merged_df = pd.merge(
    students_att_copy_df,
    students_gpa_df[['studentId', 'gradeLevel', 'YrGPA']],
    on=['studentId', 'gradeLevel'],
    how='left'
)
merged_df.drop(['DaysPresent', 'year'], axis=1, inplace=True)
merged_df = merged_df.rename(columns={'DaysUnexcused':'absences'})
merged_df['absences'] = pd.to_numeric(merged_df['absences'], errors='coerce')
merged_df.dropna(subset=['absences'], inplace=True)
merged_df['absences'] = merged_df['absences'].astype(int)
merged_df.dropna(subset=['YrGPA'], inplace=True)

st.markdown("## Correlação entre Faltas e GPA")

option_map = {
    0: "High School",
    9: "9th",
    10: "10th",
    11: "11th",
    12: "12th",
}

grade_selected = st.segmented_control(
    None,
    options=option_map.keys(),
    format_func=lambda option: option_map[option],
    selection_mode="single",
    default=0,
)

grade_level_query = "gradeLevel >= 9" if grade_selected==0 else f"gradeLevel == {grade_selected}"
#---------------------------------------------------------------------------------------------

fig_scatter = px.scatter(
    merged_df.query(grade_level_query),
    x="absences",
    y="YrGPA",
    size="YrGPA",
    color="YrGPA",
    hover_name="YrGPA",
    size_max=60,
)

def set_absences_interval(absences):
    if absences >= 0 and absences < 10:
        return "0-9"
    if absences >= 10 and absences < 20:
        return "10-19"
    if absences >= 20 and absences < 30:
        return "20-29"
    if absences >= 30 and absences < 40:
        return "30-39"
    if absences >= 40:
        return "40+"

merged_df['absences_group'] = merged_df['absences'].apply(set_absences_interval)

absences_order = ["0-9", "10-19", "20-29", "30-39", "40+"]

fig_box = px.box(
    data_frame=merged_df.query(grade_level_query),
    x="absences_group",
    y="YrGPA",
    category_orders={"absences_group":absences_order}
)

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig_scatter, theme="streamlit", use_container_width=True)
    with col2:
        st.plotly_chart(fig_box, theme="streamlit", use_container_width=True)
