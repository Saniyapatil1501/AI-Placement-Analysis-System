import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Placement Prediction System",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #f8fbff, #eef5ff);
    }
    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #1E3A8A;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #475569;
        margin-bottom: 30px;
    }
    .card {
        background-color: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }
    .result-card {
        background: linear-gradient(135deg, #e0f2fe, #f8fafc);
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
    }
    .footer {
        text-align: center;
        color: gray;
        margin-top: 30px;
        font-size: 14px;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_model():
    return joblib.load("placement_model.pkl")

model = load_model()

# -----------------------------
# Header
# -----------------------------
st.markdown('<div class="title">🎓 AI-Based Campus Placement Prediction System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict whether a student is likely to get placed based on academic and skill-based inputs.</div>', unsafe_allow_html=True)

# -----------------------------
# Layout
# -----------------------------
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📥 Enter Student Details")

    cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.5, step=0.1, format="%.2f")
    internship = st.selectbox("Internship Completed?", ["No", "Yes"])
    projects = st.number_input("Number of Projects", min_value=0, max_value=10, value=3, step=1)
    aptitude = st.number_input("Aptitude Score", min_value=0, max_value=100, value=70, step=1)
    communication = st.number_input("Communication Skills", min_value=1, max_value=10, value=7, step=1)
    technical = st.number_input("Technical Skills", min_value=1, max_value=10, value=7, step=1)
    backlogs = st.number_input("Number of Backlogs", min_value=0, max_value=10, value=0, step=1)
    certifications = st.number_input("Number of Certifications", min_value=0, max_value=10, value=2, step=1)
    workshops = st.number_input("Number of Workshops", min_value=0, max_value=10, value=2, step=1)
    hackathons = st.number_input("Number of Hackathons", min_value=0, max_value=10, value=1, step=1)
    softskills = st.number_input("Soft Skills", min_value=1, max_value=10, value=7, step=1)

    predict_button = st.button("🚀 Predict Placement")

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📘 Input Meaning")

    st.markdown("""
    - **CGPA** → Academic performance
    - **Internship** → Real-world work exposure
    - **Projects** → Practical implementation experience
    - **Aptitude Score** → Logical / problem-solving ability
    - **Communication Skills** → Speaking & presentation
    - **Technical Skills** → Coding / technical knowledge
    - **Backlogs** → Failed subjects
    - **Certifications** → Extra learning proof
    - **Workshops** → Participation in training
    - **Hackathons** → Competitive practical exposure
    - **Soft Skills** → Confidence, teamwork, adaptability
    """)

    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Prediction Logic
# -----------------------------
if predict_button:
    internship_val = 1 if internship == "Yes" else 0

    student_data = pd.DataFrame(
        [[cgpa, internship_val, projects, aptitude, communication,
          technical, backlogs, certifications, workshops,
          hackathons, softskills]],
        columns=[
            'CGPA', 'Internship', 'Projects', 'AptitudeScore',
            'CommunicationSkills', 'TechnicalSkills', 'Backlogs',
            'Certifications', 'Workshops', 'Hackathons', 'SoftSkills'
        ]
    )

    prediction = model.predict(student_data)[0]
    probability = model.predict_proba(student_data)[0][1] * 100

    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.subheader("📊 Prediction Result")

    st.progress(min(int(probability), 100))
    st.markdown(f"### Placement Probability: **{round(probability, 2)}%**")

    if prediction == 1:
        st.success("✅ Student is LIKELY TO BE PLACED")
    else:
        st.error("❌ Student is NOT LIKELY TO BE PLACED")

    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Footer
# -----------------------------
st.markdown('<div class="footer">Built using Streamlit + Machine Learning</div>', unsafe_allow_html=True)
