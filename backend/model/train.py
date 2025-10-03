import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

def load_analysis_data():
    # Simulate data - replace with your actual data loading logic
    df = pd.DataFrame({
        'transaction_id': range(1000),
        'amount': np.random.lognormal(mean=5, sigma=1, size=1000),
        'risk_score': np.random.uniform(0, 100, 1000),
        'is_fraud': np.random.choice([0, 1], size=1000, p=[0.95, 0.05]),
        'transaction_type': np.random.choice(['online', 'in-store', 'mobile'], size=1000),
        'merchant_category': np.random.choice(['retail', 'travel', 'entertainment', 'grocery'], size=1000)
    })
    return df

def create_analysis():
    st.title("Transaction Analysis")
    
    # Load data
    df = load_analysis_data()
    
    # Filters
    st.sidebar.header("Filters")
    
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(datetime.now() - timedelta(days=30), datetime.now())
    )
    
    transaction_type = st.sidebar.multiselect(
        "Transaction Type",
        options=df['transaction_type'].unique(),
        default=df['transaction_type'].unique()
    )
    
    # Analysis Sections
    tab1, tab2, tab3 = st.tabs(["Risk Analysis", "Pattern Detection", "Merchant Analysis"])
    
    with tab1:
        st.subheader("Risk Score Distribution")
        
        fig1 = px.histogram(
            df,
            x='risk_score',
            color='is_fraud',
            marginal='box',
            title='Risk Score Distribution by Fraud Status'
        )
        st.plotly_chart(fig1, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig2 = px.scatter(
                df,
                x='amount',
                y='risk_score',
                color='is_fraud',
                title='Risk Score vs Amount'
            )
            st.plotly_chart(fig2, use_container_width=True)
        
        with col2:
            fig3 = px.box(
                df,
                x='transaction_type',
                y='risk_score',
                title='Risk Score by Transaction Type'
            )
            st.plotly_chart(fig3, use_container_width=True)
    
    with tab2:
        st.subheader("Pattern Detection")
        
        # Time series pattern
        timestamps = pd.date_range(start='2023-01-01', periods=len(df), freq='H')
        df['timestamp'] = timestamps
        
        fig4 = px.line(
            df.groupby(df['timestamp'].dt.hour)['is_fraud'].mean().reset_index(),
            x='timestamp',
            y='is_fraud',
            title='Fraud Rate by Hour'
        )
        st.plotly_chart(fig4, use_container_width=True)
        
        # Pattern analysis table
        st.write("High Risk Patterns")
        pattern_df = pd.DataFrame({
            'Pattern': ['Large amount + New merchant', 'Multiple transactions < 1min', 'Cross-border payment'],
            'Risk Score': [85, 92, 78],
            'Detection Rate': ['95%', '88%', '82%']
        })
        st.table(pattern_df)
    
    with tab3:
        st.subheader("Merchant Analysis")
        
        fig5 = px.pie(
            df,
            names='merchant_category',
            title='Transaction Distribution by Merchant Category'
        )
        st.plotly_chart(fig5, use_container_width=True)
        
        # Merchant risk table
        merchant_risk = df.groupby('merchant_category').agg({
            'is_fraud': ['count', 'mean'],
            'amount': 'sum'
        }).round(4)
        merchant_risk.columns = ['Transaction Count', 'Fraud Rate', 'Total Amount']
        st.write("Merchant Category Risk Analysis")
        st.dataframe(merchant_risk)

if __name__ == "__main__":
    create_analysis()