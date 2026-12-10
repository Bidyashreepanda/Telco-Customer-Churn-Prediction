
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ChurnSense | Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #60A5FA;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #A1A1AA;
    font-size: 16px;
    margin-bottom: 30px;
}

.section-title {
    color: #60A5FA;
    font-size: 22px;
    font-weight: 700;
    padding-bottom: 8px;
    border-bottom: 1px solid #334155;
}

.result-card {
    background: linear-gradient(135deg, #172554, #1E293B);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #3B82F6;
    text-align: center;
    margin-top: 20px;
}

.metric-card {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #334155;
}

.footer {
    text-align: center;
    color: #94A3B8;
    padding: 25px;
    font-size: 13px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563EB, #7C3AED);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 25px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #6D28D9);
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD TRAINED MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("customer_churn_model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()


# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📊 ChurnSense</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Customer Churn Prediction Platform'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")

# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📌 About ChurnSense")

    st.write(
        "ChurnSense uses a Machine Learning model "
        "to predict whether a customer is likely to "
        "leave a company."
    )

    st.markdown("---")

    st.subheader("🤖 Model Information")

    st.write("**Algorithm:** Decision Tree Classifier")
    st.write("**Task:** Binary Classification")
    st.write("**Target:** Customer Churn")

    st.markdown("---")

    st.info(
        "Enter customer information and click "
        "'Predict Churn' to generate a prediction."
    )


# ==========================================
# 6. CUSTOMER INPUT FORM
# ==========================================

st.markdown(
    '<div class="section-title">👤 Customer Information</div>',
    unsafe_allow_html=True
)

st.write("Enter the customer's details below.")

with st.form("customer_form"):

    # Personal information
    st.subheader("👤 Personal Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

    with col2:
        senior = st.selectbox(
            "Senior Citizen",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    with col3:
        partner = st.selectbox(
            "Partner",
            ["Yes", "No"]
        )

    col1, col2 = st.columns(2)

    with col1:
        dependents = st.selectbox(
            "Dependents",
            ["Yes", "No"]
        )

    with col2:
        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )

    st.markdown("---")

    # Services information
    st.subheader("📡 Services Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        phone = st.selectbox(
            "Phone Service",
            ["Yes", "No"]
        )

    with col2:
        multiple = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

    with col3:
        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

    col1, col2 = st.columns(2)

    with col1:
        security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

        device = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

    with col2:
        support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

    st.markdown("---")

    # Account information
    st.subheader("💳 Account Information")

    col1, col2 = st.columns(2)

    with col1:
        contract = st.selectbox(
            "Contract Type",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

    with col2:
        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    col1, col2 = st.columns(2)

    with col1:
        monthly = st.number_input(
            "Monthly Charges ($)",
            min_value=0.0,
            value=70.0,
            step=1.0
        )

    with col2:
        total = st.number_input(
            "Total Charges ($)",
            min_value=0.0,
            value=840.0,
            step=10.0
        )

    st.markdown("---")

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn"
    )


# ==========================================
# 7. PREDICTION
# ==========================================

if submitted:

    input_data = pd.DataFrame([{

        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": device,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total

    }])

    # Generate prediction
    prediction = model.predict(input_data)[0]

    st.markdown("---")

    st.markdown(
        '<div class="section-title">📈 Prediction Results</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    if prediction == 1:

        with col1:
            st.error("⚠️ HIGH CHURN RISK")
            st.markdown(
                "### Customer is likely to leave"
            )

        with col2:
            st.markdown(
                '<div class="result-card">'
                '<h2 style="color:#F87171;">⚠️ Churn</h2>'
                '<p>Potential customer loss detected</p>'
                '</div>',
                unsafe_allow_html=True
            )

    else:

        with col1:
            st.success("✅ LOW CHURN RISK")
            st.markdown(
                "### Customer is likely to stay"
            )

        with col2:
            st.markdown(
                '<div class="result-card">'
                '<h2 style="color:#4ADE80;">✅ No Churn</h2>'
                '<p>Customer retention predicted</p>'
                '</div>',
                unsafe_allow_html=True
            )

    # Probability display
    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(input_data)[0]

        churn_probability = probabilities[
            list(model.classes_).index(1)
        ] * 100

        stay_probability = probabilities[
            list(model.classes_).index(0)
        ] * 100

        st.markdown("### 📊 Prediction Probability")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Churn Probability",
                f"{churn_probability:.2f}%"
            )
            st.progress(float(churn_probability / 100))

        with col2:
            st.metric(
                "Stay Probability",
                f"{stay_probability:.2f}%"
            )
            st.progress(float(stay_probability / 100))

        st.caption(
            "These are model-estimated probabilities, "
            "not guaranteed outcomes."
        )

    # Show submitted customer information
    with st.expander("🔎 View Customer Details"):

        st.dataframe(
            input_data,
            use_container_width=True
        )


# ==========================================
# 8. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="footer">'
    'Developed with ❤️ using Python, Scikit-learn and Streamlit'
    '<br>Customer Churn Prediction | Machine Learning Project'
    '</div>',
    unsafe_allow_html=True
)
