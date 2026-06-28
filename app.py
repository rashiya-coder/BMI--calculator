import streamlit as st

# Page Configuration
st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")

# Title
st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index (BMI)")

# Weight Input
weight_unit = st.selectbox(
    "Select Weight Unit",
    ("Kilograms (kg)", "Pounds (lb)")
)

weight = st.number_input(
    "Enter Your Weight",
    min_value=1.0,
    format="%.2f"
)

# Height Input
height_unit = st.selectbox(
    "Select Height Unit",
    ("Centimeters (cm)", "Inches (in)")
)

height = st.number_input(
    "Enter Your Height",
    min_value=1.0,
    format="%.2f"
)

# BMI Calculation
if st.button("Calculate BMI"):

    # Convert weight to kg
    if weight_unit == "Pounds (lb)":
        weight = weight * 0.453592

    # Convert height to meters
    if height_unit == "Centimeters (cm)":
        height = height / 100
    else:
        height = height * 0.0254

    bmi = weight / (height ** 2)

    st.subheader(f"📊 Your BMI is: {bmi:.2f}")

    # BMI Category
    if bmi < 18.5:
        st.warning("🟡 Category: Underweight")
        st.info("Try to eat a balanced diet and consult a healthcare professional if needed.")

    elif bmi < 25:
        st.success("🟢 Category: Normal Weight")
        st.info("Great! Keep maintaining a healthy lifestyle.")

    elif bmi < 30:
        st.warning("🟠 Category: Overweight")
        st.info("Regular exercise and a balanced diet can help improve your health.")

    else:
        st.error("🔴 Category: Obese")
        st.info("Consider consulting a healthcare professional for personalized guidance.")

    st.markdown("---")
    st.write("**BMI Categories**")
    st.write("- Underweight : Less than 18.5")
    st.write("- Normal Weight : 18.5 – 24.9")
    st.write("- Overweight : 25 – 29.9")
    st.write("- Obese : 30 and above")