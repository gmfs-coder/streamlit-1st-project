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

#-----------------------------------------------------------


#-------------------------------------------------------

st.markdown("# Relação entre notas e faltas")
st.markdown("##### Feito por: [Gustavo Silva - Computer Science Teacher & Software Developer](https://www.linkedin.com/in/gustavo-silva-a49b70327/)")

back_img = Image.open('./src/assets/students_img.webp')
st.image(back_img)
st.markdown("## Apresentação do dataset")
st.markdown("""
O dataset é um apanho de dados de **2019 até o 1º semestre de 2025**,
contendo informações sobre o desempenho escola dos alunos nesses anos
e a sua quantidade de faltas. Cada linha reflete 1 ano letivo.
**Significado de cada coluna**:
- gradeLevel: Série do aluno naquele ano
- absences: Quantidade de faltas naquele ano
- YrGPA: GPA do aluno naquele ano
#### Amostra do dataset:
""")
st.write(merged_df.head(4))

st.markdown("*Confira as outras páginas!*")
