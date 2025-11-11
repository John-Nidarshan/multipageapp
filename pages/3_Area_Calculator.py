import streamlit as st
import math

st.title("📐 Area Calculator")

shape = st.selectbox("Select Shape", ["Circle", "Rectangle", "Triangle"])

if shape == "Circle":
    r = st.number_input("Enter radius", min_value=0.0)
    if st.button("Calculate Area"):
        area = math.pi * (r ** 2)
        st.success(f"Area of circle: {area:.2f}")

elif shape == "Rectangle":
    l = st.number_input("Enter length", min_value=0.0)
    w = st.number_input("Enter width", min_value=0.0)
    if st.button("Calculate Area"):
        area = l * w
        st.success(f"Area of rectangle: {area:.2f}")

elif shape == "Triangle":
    b = st.number_input("Enter base", min_value=0.0)
    h = st.number_input("Enter height", min_value=0.0)
    if st.button("Calculate Area"):
        area = 0.5 * b * h
        st.success(f"Area of triangle: {area:.2f}")
