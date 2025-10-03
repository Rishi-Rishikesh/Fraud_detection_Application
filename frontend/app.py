import streamlit as st
import pandas as pd
import plotly.express as px
import requests
from datetime import datetime
import json

st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="🛡️",
    layout="wide"
)

# Load custom CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Home", "Predict", "Analytics"])

    if page == "Home":
        show_home()
    elif page == "Predict":
        show_predict()
    else:
        show_analytics()

def show_home():
    st.title("🛡️ Fraud Detection System")
    st.write("Welcome to the advanced fraud detection system")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Transactions", "1,234", "+12%")
    with col2:
        st.metric("Fraud Detected", "23", "-5%")
    with col3:
        st.metric("System Accuracy", "97.8%", "+0.3%")

def show_predict():
    st.title("Fraud Prediction")
    
    input_method = st.radio("Choose input method", ["Single Transaction", "Batch Upload"])
    
    if input_method == "Single Transaction":
        col1, col2 = st.columns(2)
        
        with col1:
            amount = st.number_input("Transaction Amount", min_value=0.0)
            balance = st.number_input("Account Balance", min_value=0.0)
            risk_score = st.slider("Risk Score", 0, 100, 50)
        
        with col2:
            is_weekend = st.checkbox("Is Weekend?")
            device_type = st.selectbox("Device Type", ["Mobile", "Desktop", "Tablet"])
            location_match = st.checkbox("Location Matches Usual?")
            transaction_time = st.time_input("Transaction Time")

        if st.button("Predict"):
            data = {
                "transaction_amount": amount,
                "account_balance": balance,
                "risk_score": risk_score,
                "is_weekend": is_weekend,
                "transaction_time": transaction_time.strftime("%H:%M"),
                "device_type": device_type,
                "location_match": location_match
            }
            
            response = requests.post("http://localhost:8000/predict", json=data)
            result = response.json()
            
            st.write("### Results")
            if result["prediction"] == 1:
                st.error("🚨 Fraudulent Transaction Detected!")
            else:
                st.success("✅ Transaction Appears Legitimate")
            
            st.write(f"Confidence: {result['confidence']:.2f}%")
    
    else:
        uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            st.write("Preview:", df.head())
            
            if st.button("Process Batch"):
                results = []
                for _, row in df.iterrows():
                    response = requests.post("http://localhost:8000/predict", json=row.to_dict())
                    results.append(response.json()["prediction"])
                
                df["fraud_prediction"] = results
                st.write("Results:", df)
                
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    "Download Results",
                    csv,
                    "fraud_predictions.csv",
                    "text/csv"
                )

def show_analytics():
    st.title("Analytics Dashboard")
    
    # Sample data for demonstration
    data = pd.DataFrame({
        'date': pd.date_range(start='2023-01-01', periods=100),
        'transactions': np.random.randint(100, 1000, 100),
        'fraud_rate': np.random.uniform(0.01, 0.05, 100)
    })
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig1 = px.line(data, x='date', y='transactions', title='Transaction Volume Over Time')
        st.plotly_chart(fig1)
    
    with col2:
        fig2 = px.line(data, x='date', y='fraud_rate', title='Fraud Rate Trend')
        st.plotly_chart(fig2)

if __name__ == "__main__":
    main()