from pathlib import Path

import streamlit as st

FIGURES = Path(__file__).resolve().parent.parent / "reports" / "figures"

st.title("Employee Data Analysis")
st.caption("Synthetic practice data, 1,470 employees")

st.subheader("Average salary by department")
st.image(str(FIGURES / "1_bar_salary_by_department.png"))

st.subheader("Experience and salary")
st.image(str(FIGURES / "3_scatter_experience_salary.png"))
