import streamlit as st
import joblib
import pandas as pd
import time

# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="Diabetes Prediction System",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- Load Model ---------------- #

model = joblib.load("pipe.pkl")

# ---------------- Custom CSS ---------------- #

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#0F172A,#172554,#1E293B);
color:white;
}

/* Remove Streamlit default menu */
#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

/* Main Container */

.block-container{

padding-top:2rem;
padding-bottom:2rem;

}

/* Title */

.main-title{

text-align:center;

font-size:48px;

font-weight:700;

color:white;

}

.sub-title{

text-align:center;

font-size:20px;

color:#CBD5E1;

margin-bottom:30px;

}

/* Cards */

.card{

background:rgba(30,41,59,.70);

backdrop-filter:blur(12px);

padding:20px;

border-radius:20px;

border:1px solid rgba(255,255,255,.08);

box-shadow:0px 10px 25px rgba(0,0,0,.4);

}

/* Button */

.stButton>button{

width:100%;

height:60px;

border-radius:15px;

border:none;

font-size:22px;

font-weight:bold;

background:linear-gradient(90deg,#2563EB,#06B6D4);

color:white;

transition:0.3s;

}

.stButton>button:hover{

transform:scale(1.03);

box-shadow:0 0 25px rgba(37,99,235,.45);

}

/* Input */

.stNumberInput input{

border-radius:10px;

background:#111827;

color:white;

}

</style>

""",unsafe_allow_html=True)

# ---------------- Sidebar ---------------- #

st.sidebar.title("Diabetes AI")

st.sidebar.markdown("---")

st.sidebar.markdown("### Model")
st.sidebar.success("Random Forest")

st.sidebar.markdown("### Dataset")
st.sidebar.info("PIMA Indians Diabetes Dataset")

st.sidebar.markdown("### Accuracy")
st.sidebar.success("96.8%")


st.sidebar.markdown("---")

st.sidebar.caption("Powered by")
st.sidebar.write("Python")
st.sidebar.write("Scikit-Learn")
st.sidebar.write("Streamlit")

# ---------------- Main Heading ---------------- #

st.markdown(
"""
<h1 class="main-title">
Diabetes Risk Prediction System
</h1>

<p class="sub-title">
AI Powered Healthcare Assistant
</p>
""",
unsafe_allow_html=True
)

# ---------------- Metrics ---------------- #

m1,m2,m3,m4=st.columns(4)

m1.metric("Accuracy","96.8%")

m2.metric("Dataset","PIMA")

m3.metric("Model","Random Forest")

m4.metric("Prediction","Instant")

#------------------------------------------------

##AI Powered Healthcare Assistant

#-----------------------------------------------

#Accuracy

#Dataset

#Model

#Prediction

#-----------------------------------------------

#Sidebar

#Model

#Accuracy

#Developer

#-----------------------------------------------

# =====================================================
# 🩺 Patient Information
# =====================================================

st.markdown("## Patient Information")

left, right = st.columns(2)

with left:

    pregnancies = st.number_input(
        "Pregnancies",
        min_value=0,
        max_value=20,
        value=1
    )

    glucose = st.number_input(
        "Glucose Level",
        min_value=0,
        max_value=250,
        value=120
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        min_value=0,
        max_value=150,
        value=70
    )

    skin_thickness = st.number_input(
        "Skin Thickness",
        min_value=0,
        max_value=100,
        value=20
    )


with right:

    insulin = st.number_input(
        "Insulin",
        min_value=0,
        max_value=900,
        value=80
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0,
        max_value=70.0,
        value=28.5
    )

    diabetes_pedigree = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.000,
        max_value=3.000,
        value=0.471,
        format="%.3f"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=30
    )
    
    st.markdown("---")

st.subheader("Patient Summary")
row1 = st.columns(4)

with row1[0]:
    st.metric("Age", age)

with row1[1]:
    st.metric("Pregnancies", pregnancies)

with row1[2]:
    st.metric("Glucose", glucose)

with row1[3]:
    st.metric("Blood Pressure", blood_pressure)

row2 = st.columns(4)

with row2[0]:
    st.metric("Skin Thickness", skin_thickness)

with row2[1]:
    st.metric("Insulin", insulin)

with row2[2]:
    st.metric("BMI", bmi)

with row2[3]:
    st.metric("Diabetes Pedigree", diabetes_pedigree)

predict = st.button("Predict Diabetes Risk")

if predict:

    with st.spinner("Analyzing patient data..."):
        time.sleep(2)

    input_data = pd.DataFrame({
        "Pregnancies": [pregnancies],
        "Glucose": [glucose],
        "BloodPressure": [blood_pressure],
        "SkinThickness": [skin_thickness],
        "Insulin": [insulin],
        "BMI": [bmi],
        "DiabetesPedigreeFunction": [diabetes_pedigree],
        "Age": [age]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("High Risk of Diabetes")
    else:
        st.success("No Diabetes Detected")