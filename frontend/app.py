
import streamlit as st
import requests


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="🛡️",
    layout="wide"
)


# -------------------------------
# API CONFIGURATION
# -------------------------------

API_URL = "http://127.0.0.1:8000/predict"


# -------------------------------
# PAGE HEADER
# -------------------------------

st.title("🛡️ Transaction Fraud Detection")
st.write(
    "Analyze financial transactions using our "
    "Machine Learning-powered fraud detection system."
)

st.divider()


# -------------------------------
# TRANSACTION INPUT FORM
# -------------------------------

st.subheader("Enter Transaction Details")

with st.form("transaction_form"):

    col1, col2 = st.columns(2)

    with col1:

        step = st.number_input(
            "Transaction Step",
            min_value=1,
            value=9
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["PAYMENT", "TRANSFER", "CASH_OUT",
             "CASH_IN", "DEBIT"]
        )

        amount = st.number_input(
            "Transaction Amount",
            min_value=0.0,
            value=200000.0
        )

        oldbalanceOrg = st.number_input(
            "Sender's Original Balance",
            min_value=0.0,
            value=100000.0
        )

    with col2:

        oldbalanceDest = st.number_input(
            "Receiver's Original Balance",
            min_value=0.0,
            value=0.0
        )

        hour_of_day = st.slider(
            "Transaction Hour",
            min_value=0,
            max_value=23,
            value=14
        )

        time_period = st.selectbox(
            "Time Period",
            ["Morning", "Afternoon", "Evening", "Night"]
        )

        hour_sin = st.number_input(
            "Hour Sin",
            value=0.0,
            format="%.4f"
        )

        hour_cos = st.number_input(
            "Hour Cos",
            value=0.0,
            format="%.4f"
        )

    submitted = st.form_submit_button(
        "Detect Fraud",
        use_container_width=True
    )


# -------------------------------
# PREDICTION
# -------------------------------

if submitted:

    transaction_data = {
        "step": step,
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "oldbalanceDest": oldbalanceDest,
        "hour_of_day": hour_of_day,
        "time_period": time_period,
        "hour_sin": hour_sin,
        "hour_cos": hour_cos
    }

    try:

        response = requests.post(
            API_URL,
            json=transaction_data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        st.divider()
        st.subheader("Prediction Result")

        probability = result["fraud_probability"]
        prediction = result["prediction"]

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Fraud Probability",
                f"{probability * 100:.2f}%"
            )

        with col2:
            st.metric(
                "Prediction",
                result["result"]
            )

        if prediction == 1:
            st.error(
                "⚠️ This transaction has been classified as FRAUD."
            )
        else:
            st.success(
                "✅ This transaction has been classified as LEGITIMATE."
            )

    except requests.exceptions.ConnectionError:

        st.error(
            "Unable to connect to the FastAPI backend. "
            "Please ensure the backend is running."
        )

    except requests.exceptions.HTTPError as e:

        st.error(f"API Error: {e.response.text}")

    except requests.exceptions.RequestException as e:

        st.error(f"Request failed: {str(e)}")
