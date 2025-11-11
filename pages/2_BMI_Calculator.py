import streamlit as st

st.title("⚖️ BMI Calculator")

weight = st.number_input("Enter your weight (kg)", min_value=0.0)
height = st.number_input("Enter your height (m)", min_value=0.0)

if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.write(f"Your BMI is: **{bmi:.2f}**")

        if bmi < 18.5:
            st.warning("Underweight")
        elif 18.5 <= bmi < 25:
            st.success("Normal weight")
        elif 25 <= bmi < 30:
            st.warning("Overweight")
        else:
            st.error("Obese")
    else:
        st.error("Height must be greater than zero.")
