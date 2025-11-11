import streamlit as st
import math

st.title("🧮 Calculator App")

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

operation = st.selectbox("Select Operation", [
    "Add (+)", "Subtract (-)", "Multiply (*)", "Divide (/)",
    "Simple Interest", "Compound Interest", "Square", "Square Root"
])

if st.button("Calculate"):
    result = None

    if operation == "Add (+)":
        result = num1 + num2
    elif operation == "Subtract (-)":
        result = num1 - num2
    elif operation == "Multiply (*)":
        result = num1 * num2
    elif operation == "Divide (/)":
        result = num1 / num2 if num2 != 0 else "Error: Division by zero"
    elif operation == "Simple Interest":
        result = (num1 * num2 * 1) / 100
    elif operation == "Compound Interest":
        result = num1 * (pow((1 + num2 / 100), 1) - 1)
    elif operation == "Square":
        result = num1 ** 2
    elif operation == "Square Root":
        result = math.sqrt(num1)

    st.success(f"Result: {result}")
