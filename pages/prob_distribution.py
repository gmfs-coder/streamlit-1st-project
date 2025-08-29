import streamlit as st
import pandas as pd 
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
from numpy.random import default_rng as rng
st.set_page_config(layout='wide')
#-----------------------------------------------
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

#----------------------------------------------------------
option_map = {
    1: "0-9 faltas",
    2: "10-19 faltas",
    3: "20+ faltas",
}
st.header("Distribuição Geral de GPA")
absences_selected = st.segmented_control(
    "Search by grade level",
    options=option_map.keys(),
    format_func=lambda option: option_map[option],
    selection_mode="single",
    default=1,
)

def get_absences_filter(absences_selected):
    if absences_selected == 1:
        return "absences >= 0 and absences <= 9"
    if absences_selected == 2:
        return "absences >= 10 and absences <= 19"
    if absences_selected == 3:
        return "absences >= 20"

if absences_selected != 0:
    merged_df = merged_df.query(get_absences_filter(absences_selected))
    
total_students = len(merged_df)

a_students = merged_df.query("YrGPA >= 3.6 and YrGPA <= 4.0")
count_a_students = len(a_students)
prob_a = (count_a_students / total_students) * 100

b_students = merged_df.query("YrGPA >= 3.0 and YrGPA < 3.6")
count_b_students = len(b_students)
prob_b = (count_b_students / total_students) * 100

c_students = merged_df.query("YrGPA < 3.0")
count_c_students = len(c_students)
prob_c = (count_c_students / total_students) * 100

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        st.html("<br><br>")
        st.metric(
            label="Probabilidade de nota 'A' (GPA >= 3.6)",
            value=f"{prob_a:.2f}%")
        st.metric(
            label="Probabilidade de nota 'B' (GPA 3.0-3.5)",
            value=f"{prob_b:.2f}%"
        )
        st.metric(
            label="Probabilidade de nota menor que 'C' (GPA < 3.0)",
            value=f"{prob_c:.2f}%")
    with col2:
        fig = px.histogram(
            merged_df,
            x="YrGPA",
            labels={'YrGPA': 'GPA'},
            nbins=25, # Adjust the number of bins as needed
            text_auto=True
        )
        fig.update_layout(yaxis_title="Número de Alunos")
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
