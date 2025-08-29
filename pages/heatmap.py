import streamlit as st
import pandas as pd 
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
from numpy.random import default_rng as rng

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

#--------------------------------------------------

st.markdown("## Mapa de correlação das variáveis")

option_map = {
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
    default=9,
    key="heatmap"
)

grade_level_query = "gradeLevel >= 9" if grade_selected==0 else f"gradeLevel == {grade_selected}"

# -------------------------------------------------

matriz_correlacao = merged_df.query(grade_level_query).corr()
matriz_correlacao.drop('gradeLevel', axis=1, inplace=True) 
matriz_correlacao.drop('gradeLevel', axis=0, inplace=True) 
matriz_correlacao.drop('studentId', axis=1, inplace=True) 
matriz_correlacao.drop('studentId', axis=0, inplace=True) 
mask = np.triu(np.ones_like(matriz_correlacao, dtype=bool), k=1)

matriz_corr_masked = matriz_correlacao.mask(mask)

fig1 = px.imshow(
    matriz_corr_masked,
    text_auto=".0%",  # Change this to format as a percentage with 0 decimal places
    aspect="auto",
    labels=dict(color="Correlação"),
    color_continuous_scale='RdBu_r'
)


st.plotly_chart(fig1, theme="streamlit", use_container_width=True)
