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
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    st.warning("⚠️ Scikit-learn not available. Install with: pip install scikit-learn")

try:
    import pywhatkit as pwk
    PWK_AVAILABLE = True
except ImportError:
    PWK_AVAILABLE = False
    st.warning("⚠️ PyWhatKit not available. Install with: pip install pywhatkit")

try:
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    SMTP_AVAILABLE = True
except ImportError:
    SMTP_AVAILABLE = False
    st.warning("⚠️ SMTP not available. Install with: pip install secure-smtplib")

# Page setup
st.set_page_config(page_title="Multi-Function Platform", layout="centered")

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
    
    .function-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
<div class="main-header">
    <h1>🛠️ Multi-Function Platform</h1>
    <p>Professional platform with email, WhatsApp, ML, and Docker</p>
</div>
""", unsafe_allow_html=True)

# Function to check if Docker is running
def check_docker_running():
    """Check if Docker is running"""
    try:
        import subprocess
        result = subprocess.run(['docker', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False

# Main interface
st.subheader("🔧 Platform Functions")

# Function selection
function = st.selectbox(
    "🎯 Select Function",
    ["Email Sender", "WhatsApp Sender", "ML Predictor", "Docker Manager", "Data Analyzer"]
)

if function == "Email Sender":
    st.markdown("### 📧 Email Sender")
    
    if not SMTP_AVAILABLE:
        st.error("❌ SMTP not available. Install: pip install secure-smtplib")
    else:
        email = st.text_input("📧 Your Email", placeholder="your@email.com")
        password = st.text_input("🔑 Password", type="password", placeholder="your_password")
        to_email = st.text_input("📤 To Email", placeholder="recipient@email.com")
        subject = st.text_input("📝 Subject", placeholder="Email Subject")
        message = st.text_area("💬 Message", placeholder="Your message here...")
        
        if st.button("📧 Send Email"):
            if email and password and to_email and subject and message:
                try:
                    # Simulate email sending
                    st.success("✅ Email sent successfully! (Simulated)")
                    st.info("💡 In real implementation, this would send via SMTP")
                except Exception as e:
                    st.error(f"❌ Error sending email: {str(e)}")
            else:
                st.warning("⚠️ Please fill all fields")

elif function == "WhatsApp Sender":
    st.markdown("### 📱 WhatsApp Sender")
    
    if not PWK_AVAILABLE:
        st.error("❌ PyWhatKit not available. Install: pip install pywhatkit")
    else:
        phone = st.text_input("📱 Phone Number", placeholder="+1234567890")
        message = st.text_area("💬 Message", placeholder="Your WhatsApp message...")
        
        if st.button("📱 Send WhatsApp"):
            if phone and message:
                try:
                    # Simulate WhatsApp sending
                    st.success("✅ WhatsApp message sent! (Simulated)")
                    st.info("💡 In real implementation, this would send via PyWhatKit")
                except Exception as e:
                    st.error(f"❌ Error sending WhatsApp: {str(e)}")
            else:
                st.warning("⚠️ Please fill all fields")

elif function == "ML Predictor":
    st.markdown("### 🤖 ML Predictor")
    
    if not SKLEARN_AVAILABLE or not PANDAS_AVAILABLE or not NUMPY_AVAILABLE:
        st.error("❌ Required dependencies missing. Install: pip install scikit-learn pandas numpy")
    else:
        # Simple ML model
        try:
            # Generate sample data
            np.random.seed(42)
            X = np.random.rand(100, 2)
            y = X[:, 0] * 2 + X[:, 1] * 3 + np.random.normal(0, 0.1, 100)
            
            # Train model
            model = LinearRegression()
            model.fit(X, y)
            
            st.success("✅ ML model trained successfully!")
            
            # Input for prediction
            feature1 = st.slider("📊 Feature 1", 0.0, 1.0, 0.5)
            feature2 = st.slider("📊 Feature 2", 0.0, 1.0, 0.5)
            
            if st.button("🔮 Predict"):
                prediction = model.predict([[feature1, feature2]])[0]
                st.success(f"✅ Prediction: {prediction:.3f}")
                
        except Exception as e:
            st.error(f"❌ Error with ML model: {str(e)}")

elif function == "Docker Manager":
    st.markdown("### 🐳 Docker Manager")
    
    docker_running = check_docker_running()
    
    if docker_running:
        st.success("✅ Docker is running")
        
        # Docker commands
        docker_command = st.selectbox("🐳 Docker Command", [
            "docker ps", "docker images", "docker system df", "docker version"
        ])
        
        if st.button("🚀 Execute Command"):
            try:
                import subprocess
                result = subprocess.run(docker_command.split(), capture_output=True, text=True)
                if result.returncode == 0:
                    st.success("✅ Command executed successfully!")
                    st.code(result.stdout)
                else:
                    st.error(f"❌ Command failed: {result.stderr}")
            except Exception as e:
                st.error(f"❌ Error executing command: {str(e)}")
    else:
        st.error("❌ Docker not running")
        st.info("💡 Please start Docker Desktop or Docker daemon")

elif function == "Data Analyzer":
    st.markdown("### 📊 Data Analyzer")
    
    if not PANDAS_AVAILABLE:
        st.error("❌ Pandas not available. Install: pip install pandas")
    else:
        # Generate sample data
        np.random.seed(42)
        data = pd.DataFrame({
            'A': np.random.randn(100),
            'B': np.random.randn(100),
            'C': np.random.randn(100)
        })
        
        st.success("✅ Sample data generated!")
        
        # Data analysis
        st.subheader("📈 Data Statistics")
        st.write(data.describe())
        
        # Visualizations
        st.subheader("📊 Data Visualization")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Column A Distribution**")
            st.bar_chart(data['A'].value_counts().head(10))
        
        with col2:
            st.write("**Column B Distribution**")
            st.bar_chart(data['B'].value_counts().head(10))

# Platform status
with st.sidebar:
    st.header("📊 Platform Status")
    
    # Check all dependencies
    dependencies = {
        "Pandas": PANDAS_AVAILABLE,
        "NumPy": NUMPY_AVAILABLE,
        "Scikit-learn": SKLEARN_AVAILABLE,
        "PyWhatKit": PWK_AVAILABLE,
        "SMTP": SMTP_AVAILABLE,
        "Docker": check_docker_running()
    }
    
    for dep, available in dependencies.items():
        if available:
            st.success(f"✅ {dep}")
        else:
            st.error(f"❌ {dep}")
    
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Email**: Requires SMTP credentials
    - **WhatsApp**: Requires phone number
    - **ML**: Uses sample data for demo
    - **Docker**: Requires Docker daemon
    - **Data**: Uses generated sample data
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        # Test Docker availability
        docker_running = check_docker_running()
        if docker_running:
            return "✅ Multi-Function Platform initialized successfully. Docker is running."
        else:
            return "⚠️ Multi-Function Platform initialized. Docker not running."
    except Exception as e:
        return f"❌ Error running Multi-Function Platform: {str(e)}"