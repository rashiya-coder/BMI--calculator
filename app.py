import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Title
st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index (BMI)")

st.markdown("---")

# Weight Input
weight_unit = st.selectbox(
    "Select Weight Unit",
    ["Kilograms (kg)", "Pounds (lb)"]
)

weight = st.number_input(
    "Enter Your Weight",
    min_value=1.0,
    value=60.0,
    format="%.1f"
)

# Height Input
height_unit = st.selectbox(
    "Select Height Unit",
    ["Centimeters (cm)", "Inches (in)"]
)

height = st.number_input(
    "Enter Your Height",
    min_value=1.0,
    value=170.0,
    format="%.1f"
)

st.markdown("---")

if st.button("Calculate BMI"):

    # Convert Weight to kg
    if weight_unit == "Pounds (lb)":
        weight = weight * 0.453592

    # Convert Height to meters
    if height_unit == "Centimeters (cm)":
        height = height / 100
    else:
        height = height * 0.0254

    # BMI
    bmi = weight / (height ** 2)

    st.subheader(f"📊 Your BMI is **{bmi:.2f}**")

    # BMI Meter
    progress = min(bmi / 40, 1.0)
    st.progress(progress)
    st.caption("BMI Scale (0 - 40)")

    st.markdown("---")

    # Healthy Weight Range
    min_weight = 18.5 * (height ** 2)
    max_weight = 24.9 * (height ** 2)

    st.subheader("🎯 Healthy Weight Range")

    st.success(
        f"For your height, your healthy weight should be between "
        f"**{min_weight:.1f} kg** and **{max_weight:.1f} kg**."
    )

    st.markdown("---")

    # BMI Category
    if bmi < 18.5:
        st.warning("🟡 Category: Underweight")
        gain = min_weight - weight
        st.write(f"📈 You need to gain approximately **{gain:.1f} kg**.")
        st.info("🥗 Eat a balanced diet with enough protein and calories. Strength training may also help.")

    elif bmi < 25:
        st.success("🟢 Category: Normal Weight")
        st.balloons()
        st.info("🎉 Excellent! You're in the healthy BMI range. Keep maintaining a balanced diet and regular exercise.")

    elif bmi < 30:
        st.warning("🟠 Category: Overweight")
        lose = weight - max_weight
        st.write(f"📉 You need to lose approximately **{lose:.1f} kg**.")
        st.info("🚶 Exercise regularly, eat a balanced diet, and aim for gradual, sustainable weight loss.")

    else:
        st.error("🔴 Category: Obese")
        lose = weight - max_weight
        st.write(f"📉 You need to lose approximately **{lose:.1f} kg**.")
        st.info("❤️ Consider consulting a healthcare professional for personalized advice.")

    st.markdown("---")

    st.subheader("📚 BMI Categories")

    st.write("🟡 Underweight : BMI below **18.5**")
    st.write("🟢 Normal Weight : BMI **18.5 - 24.9**")
    st.write("🟠 Overweight : BMI **25 - 29.9**")
    st.write("🔴 Obese : BMI **30 and above**")

    st.markdown("---")

    st.caption("⚠️ This calculator is intended for adults and provides an estimate only. Consult a healthcare professional for medical advice.")