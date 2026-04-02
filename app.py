import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title(" Student Productivity Analyzer")
st.caption("Predict your productivity based on daily habits")

st.write("Fill all details:")
st.markdown("""
    <style>
    .stApp {
        background-color: #f0f6ff;
    }

    h1, h2, h3 {
        color: #0a58ca;
    }

    .stButton>button {
        background-color: #0a58ca;
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
    }

    .stButton>button:hover {
        background-color: #084298;
        color: white;
    }

    .stNumberInput, .stSelectbox, .stSlider {
        background-color: #ffffff;
        border-radius: 8px;
        padding: 5px;
    }
    </style>
""", unsafe_allow_html=True)
# -------- Inputs --------
col1, col2 = st.columns(2)
# -------- Layout --------
col1, col2 = st.columns(2)

# LEFT SIDE
with col1:
    age = st.number_input("Age", 10, 100)
    study_hours = st.number_input("Study Hours per Day", 0.0, 15.0)
    social_media = st.number_input("Social Media Hours", 0.0, 10.0)
    attendance = st.number_input("Attendance %", 0, 100)
    sleep = st.number_input("Sleep Hours", 0.0, 12.0)

# RIGHT SIDE
with col2:
    netflix = st.number_input("Netflix Hours", 0.0, 10.0)
    exercise = st.number_input("Exercise Frequency", 0, 7)
    mental_health = st.slider("Mental Health Rating", 1, 10)

    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    job = st.selectbox("Part Time Job", ["Yes", "No"])

col3, col4 = st.columns(2)

with col3:
    diet = st.selectbox("Diet Quality", ["Good", "Average", "Poor"])
    parent_edu = st.selectbox("Parental Education", ["High School", "Bachelor", "Master"])

with col4:
    internet = st.selectbox("Internet Quality", ["Good", "Average", "Poor"], key="internet_quality")
    extra = st.selectbox("Extracurricular Participation", ["Yes", "No"], key="extra_participation")





# -------- Categorical (encoded manually) --------

gender_Male = 1 if gender == "Male" else 0
gender_Other = 1 if gender == "Other" else 0

part_time_job_Yes = 1 if job == "Yes" else 0

diet_quality_Good = 1 if diet == "Good" else 0
diet_quality_Poor = 1 if diet == "Poor" else 0

parent_high = 1 if parent_edu == "High School" else 0
parent_master = 1 if parent_edu == "Master" else 0

internet_good = 1 if internet == "Good" else 0
internet_poor = 1 if internet == "Poor" else 0

extra_yes = 1 if extra == "Yes" else 0

# -------- Prediction --------
if st.button("Predict"):

    input_data = [
        age, study_hours, social_media, netflix,
        attendance, sleep, exercise, mental_health,
        gender_Male, gender_Other,
        part_time_job_Yes,
        diet_quality_Good, diet_quality_Poor,
        parent_high, parent_master,
        internet_good, internet_poor,
        extra_yes
    ]

    result = model.predict([input_data])

    if result[0] > 80:
     st.success(f" High Productivity: {round(result[0],2)}")

    elif result[0] > 50:
      st.warning(f" Moderate Productivity: {round(result[0],2)}")
    else:
      st.error(f" Low Productivity: {round(result[0],2)}")