import streamlit as st
import os

# Try to import required modules with fallbacks
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    st.warning("⚠️ Pandas not available. Install with: pip install pandas")

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False
    st.warning("⚠️ NumPy not available. Install with: pip install numpy")

try:
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import mean_squared_error, r2_score
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    st.warning("⚠️ Scikit-learn not available. Install with: pip install scikit-learn")

# Page setup
st.set_page_config(page_title="Diamond Price Predictor", layout="centered")

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    .prediction-box {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
<div class="main-header">
    <h1>💎 Diamond Price Predictor</h1>
    <p>ML-powered diamond price estimation using Linear Regression</p>
</div>
""", unsafe_allow_html=True)

# Initialize model
model = None
X_train = None
X_test = None
y_train = None
y_test = None

if SKLEARN_AVAILABLE and PANDAS_AVAILABLE and NUMPY_AVAILABLE:
    try:
        # Load or create sample data
        csv_file = "data/solitaire.csv"
        if os.path.exists(csv_file):
            df = pd.read_csv(csv_file)
        else:
            # Create sample data if file doesn't exist
            np.random.seed(42)
            n_samples = 1000
            
            # Generate realistic diamond data
            carat = np.random.uniform(0.1, 5.0, n_samples)
            cut = np.random.choice(['Fair', 'Good', 'Very Good', 'Premium', 'Ideal'], n_samples)
            clarity = np.random.choice(['I1', 'SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF'], n_samples)
            
            # Price calculation based on carat and quality
            base_price = carat * 5000
            cut_multiplier = {'Fair': 0.8, 'Good': 0.9, 'Very Good': 1.0, 'Premium': 1.2, 'Ideal': 1.5}
            clarity_multiplier = {'I1': 0.6, 'SI2': 0.7, 'SI1': 0.8, 'VS2': 0.9, 'VS1': 1.0, 'VVS2': 1.3, 'VVS1': 1.6, 'IF': 2.0}
            
            price = []
            for i in range(n_samples):
                p = base_price[i] * cut_multiplier[cut[i]] * clarity_multiplier[clarity[i]]
                price.append(p + np.random.normal(0, p * 0.1))  # Add some noise
            
            df = pd.DataFrame({
                'Carat': carat,
                'Cut': cut,
                'Clarity': clarity,
                'Price_INR': price
            })
            
            # Save the sample data
            os.makedirs("data", exist_ok=True)
            df.to_csv(csv_file, index=False)
        
        # Prepare features
        df_encoded = pd.get_dummies(df, columns=['Cut', 'Clarity'])
        
        # Select features for model
        feature_columns = [col for col in df_encoded.columns if col not in ['Price_INR']]
        X = df_encoded[feature_columns]
        y = df_encoded['Price_INR']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        model = LinearRegression()
        model.fit(X_train, y_train)
        
        # Calculate metrics
        y_pred = model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        st.success("✅ Model trained successfully!")
        
        # Display metrics
        col1, col2 = st.columns(2)
        with col1:
            st.metric("R² Score", f"{r2:.3f}")
        with col2:
            st.metric("Mean Squared Error", f"{mse:.2f}")
            
    except Exception as e:
        st.error(f"❌ Error training model: {str(e)}")
        model = None

# Input form
st.subheader("🔮 Predict Diamond Price")

if model is not None:
    col1, col2 = st.columns(2)
    
    with col1:
        carat = st.slider("💎 Carat Weight", 0.1, 5.0, 1.0, 0.1)
        cut = st.selectbox("✂️ Cut Quality", ['Fair', 'Good', 'Very Good', 'Premium', 'Ideal'])
    
    with col2:
        clarity = st.selectbox("🔍 Clarity", ['I1', 'SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF'])
    
    if st.button("💎 Predict Price"):
        try:
            # Create input data
            input_data = pd.DataFrame({
                'Carat': [carat],
                'Cut': [cut],
                'Clarity': [clarity]
            })
            
            # Encode categorical variables
            input_encoded = pd.get_dummies(input_data, columns=['Cut', 'Clarity'])
            
            # Ensure all columns match training data
            for col in feature_columns:
                if col not in input_encoded.columns:
                    input_encoded[col] = 0
            
            # Reorder columns to match training data
            input_encoded = input_encoded[feature_columns]
            
            # Make prediction
            prediction = model.predict(input_encoded)[0]
            
            # Display result
            st.markdown(f"""
            <div class="prediction-box">
                <h2>💰 Predicted Price</h2>
                <h1 style="color: #667eea; font-size: 2.5rem;">₹{prediction:,.2f}</h1>
                <p>For a {carat} carat {cut} cut {clarity} clarity diamond</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Additional insights
            st.subheader("📊 Price Insights")
            
            # Compare with average
            avg_price = df['Price_INR'].mean()
            if prediction > avg_price:
                st.info(f"💡 This diamond is {((prediction - avg_price) / avg_price * 100):.1f}% above average price")
            else:
                st.info(f"💡 This diamond is {((avg_price - prediction) / avg_price * 100):.1f}% below average price")
            
            # Price range for similar diamonds
            similar_diamonds = df[
                (df['Carat'].between(carat * 0.9, carat * 1.1)) &
                (df['Cut'] == cut) &
                (df['Clarity'] == clarity)
            ]
            
            if len(similar_diamonds) > 0:
                min_price = similar_diamonds['Price_INR'].min()
                max_price = similar_diamonds['Price_INR'].max()
                st.info(f"📈 Price range for similar diamonds: ₹{min_price:,.2f} - ₹{max_price:,.2f}")
            
        except Exception as e:
            st.error(f"❌ Error making prediction: {str(e)}")

else:
    st.error("❌ Model not available. Please check dependencies.")
    st.info("💡 Required packages: pandas, numpy, scikit-learn")

# Model information
with st.sidebar:
    st.header("📊 Model Information")
    
    if model is not None:
        st.success("✅ Model Status: Trained")
        st.info(f"📈 Training Samples: {len(X_train)}")
        st.info(f"🧪 Test Samples: {len(X_test)}")
        
        # Feature importance (coefficients)
        st.subheader("🔍 Feature Importance")
        feature_importance = pd.DataFrame({
            'Feature': feature_columns,
            'Coefficient': model.coef_
        }).sort_values('Coefficient', key=abs, ascending=False)
        
        for _, row in feature_importance.head(5).iterrows():
            st.write(f"• {row['Feature']}: {row['Coefficient']:.2f}")
    
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Carat**: Higher carat = higher price
    - **Cut**: Ideal > Premium > Very Good > Good > Fair
    - **Clarity**: IF > VVS1 > VVS2 > VS1 > VS2 > SI1 > SI2 > I1
    """)
    
    st.markdown("### 🔧 Dependencies")
    st.markdown("""
    Required packages:
    - pandas
    - numpy  
    - scikit-learn
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        if not SKLEARN_AVAILABLE or not PANDAS_AVAILABLE or not NUMPY_AVAILABLE:
            return "❌ Required dependencies missing. Install: pip install pandas numpy scikit-learn"
        
        if model is None:
            return "❌ Model not trained. Please check data and dependencies."
        
        # Test the model with sample data
        test_input = [[0.5, 2, 3]]  # Sample diamond features
        test_prediction = model.predict(test_input)[0]
        return f"✅ Diamond Estimator initialized successfully. Sample prediction: ₹{test_prediction:,.2f}"
    except Exception as e:
        return f"❌ Error running Diamond Estimator: {str(e)}"