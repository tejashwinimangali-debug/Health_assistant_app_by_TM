import streamlit as st

st.set_page_config(page_title="Health AI Assistant", page_icon="💖", layout="centered")

# Website Title
st.markdown("<h1 style='text-align:center;color:#FF4B4B;'>💖 Health AI Assistant</h1>", unsafe_allow_html=True)
st.write("Welcome! Enter your details to check your health, BMI, and get AI-powered tips.")

# Sidebar Navigation
menu = st.sidebar.radio(
    "📌 Choose a Feature",
    ["🏠 Home", "🧮 BMI Calculator", "💧 Water Reminder", "😴 Sleep Reminder", "✨ AI Tips"]
)

# HOME
if menu == "🏠 Home":
    st.subheader("👋 Welcome to Your Health AI Assistant")
    st.write("""
    This app helps you stay healthy every day with:
    - BMI calculation  
    - Water intake reminder  
    - Sleep tracker  
    - Personalized AI health tips  
    """)
    st.info("Use the sidebar to explore all features!")

# BMI CALCULATOR
elif menu == "🧮 BMI Calculator":
    st.subheader("🧮 Check Your BMI")

    age = st.number_input("Age (years)", min_value=1, max_value=120)
    height = st.number_input("Height (cm)", min_value=50, max_value=250)
    weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0)

    if st.button("Calculate BMI"):
        height_m = height / 100
        bmi = weight / (height_m * height_m)

        st.success(f"Your BMI is **{bmi:.2f}**")

        # BMI ranges
        if bmi < 18.5:
            category = "Underweight 😔"
            advice = "Eat nutritious, high-calorie foods."
        elif bmi < 25:
            category = "Normal Weight 🟢"
            advice = "Maintain your routine and stay active."
        elif bmi < 30:
            category = "Overweight 🟡"
            advice = "Exercise daily and reduce sugar."
        else:
            category = "Obese 🔴"
            advice = "Consult a doctor and reduce junk food."

        st.info(f"**Category:** {category}")
        st.write(f"**Tip:** {advice}")

# WATER REMINDER
elif menu == "💧 Water Reminder":
    st.subheader("💧 Daily Water Intake Tracker")

    glasses = st.slider("How many glasses of water have you drunk today?", min_value=0, max_value=15, value=0)
    if st.button("Check Hydration Status"):
        recommended_glasses = 
