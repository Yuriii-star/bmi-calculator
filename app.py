
import streamlit as st

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index")

st.divider()

weight = st.number_input(
    "Enter your weight (kg)",
    min_value=0.1,
    value=60.0,
    step=1.0
)

height = st.number_input(
    "Enter your height (m)",
    min_value=0.1,
    value=1.65,
    step=0.01,
    format="%.2f"
)

if st.button("Calculate BMI", use_container_width=True):

    bmi = weight / (height ** 2)

    st.subheader("Your Result")
    st.metric("Your BMI", f"{bmi:.2f}")

    if bmi < 18.5:
        st.info("Result: Underweight")
        st.write(
            "Tip: Eat balanced meals and consult "
            "a healthcare professional."
        )

    elif bmi < 25:
        st.success("Result: Normal")
        st.write(
            "Tip: Keep eating balanced meals "
            "and stay active."
        )

    elif bmi < 30:
        st.warning("Result: Overweight")
        st.write(
            "Tip: Focus on healthy habits, sleep, "
            "and regular activity."
        )

    else:
        st.info("Result: High BMI")
        st.write(
            "Tip: Talk to a healthcare professional "
            "for advice."
        )

st.divider()
st.caption("Thank you for using BMI Calculator!")

st.caption(
    "BMI categories shown are adult reference categories. "
    "Teenagers need age- and sex-specific interpretation."
)
