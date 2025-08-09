import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
import plotly.express as px
import plotly.graph_objects as go

def main():
    try:
        st.set_page_config(
            page_title="Air Quality Analysis",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    except:
        pass  # Page config might already be set

    # Custom styling
    st.markdown("""
    <style>
    .stApp {
        background-color: #0F172A;
        color: #F1F5F9;
    }
    .main .block-container {
        max-width: 1200px;
        padding: 2rem;
    }
    h1, h2, h3 {
        color: #E2E8F0;
    }
    </style>
    """, unsafe_allow_html=True)

    # Page title
    st.title("🌬️ Air Quality Analysis")
    st.markdown("Analyze and predict air quality impacts on health using machine learning")

    # Load and process data
    try:
        data = pd.read_csv('air_quality_health_dataset.csv')
        
        # Data Overview
        st.header("📊 Data Overview")
        st.dataframe(data.head())
        
        # Basic Statistics
        st.header("📈 Statistical Summary")
        st.write(data.describe())
        
        # Visualizations
        st.header("🎨 Data Visualizations")
        
        # Select columns for visualization
        numeric_cols = data.select_dtypes(include=['float64', 'int64']).columns
        
        col1, col2 = st.columns(2)
        
        with col1:
            x_axis = st.selectbox('Select X-axis', numeric_cols)
            y_axis = st.selectbox('Select Y-axis', numeric_cols)
            
            fig = px.scatter(data, x=x_axis, y=y_axis, 
                           title=f'{y_axis} vs {x_axis}')
            st.plotly_chart(fig)
        
        with col2:
            hist_col = st.selectbox('Select column for histogram', numeric_cols)
            fig = px.histogram(data, x=hist_col, 
                             title=f'Distribution of {hist_col}')
            st.plotly_chart(fig)
        
        # Model Training
        st.header("🤖 Machine Learning Model")
        
        # Feature Selection
        feature_cols = st.multiselect('Select features for prediction', 
                                    numeric_cols,
                                    default=list(numeric_cols[:3]))
        target_col = st.selectbox('Select target variable', 
                                numeric_cols,
                                index=len(numeric_cols)-1)
        
        if st.button('Train Model'):
            # Prepare data
            X = data[feature_cols]
            y = data[target_col]
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                               test_size=0.2, 
                                                               random_state=42)
            
            # Scale features
            scaler = StandardScaler()
            X_train_scaled = scaler.fit_transform(X_train)
            X_test_scaled = scaler.transform(X_test)
            
            # Train model
            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train_scaled, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test_scaled)
            
            # Calculate metrics
            mse = np.mean((y_test - y_pred) ** 2)
            rmse = np.sqrt(mse)
            r2 = model.score(X_test_scaled, y_test)
            
            # Display results
            st.subheader('Model Performance')
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric('MSE', f'{mse:.2f}')
            with col2:
                st.metric('RMSE', f'{rmse:.2f}')
            with col3:
                st.metric('R² Score', f'{r2:.2f}')
            
            # Feature importance
            importance_df = pd.DataFrame({
                'Feature': feature_cols,
                'Importance': model.feature_importances_
            }).sort_values('Importance', ascending=False)
            
            fig = px.bar(importance_df, x='Feature', y='Importance',
                        title='Feature Importance')
            st.plotly_chart(fig)
            
    except FileNotFoundError:
        st.error("Error: Could not find the air quality dataset file.")
        st.info("Please ensure 'air_quality_health_dataset.csv' is in the project directory.")
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.info("Please check your data and try again.")

if __name__ == "__main__":
    main()
