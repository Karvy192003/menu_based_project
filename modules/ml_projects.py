import streamlit as st
import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

def show_titanic_project():
    try:
        # Import Titanic module from project root
        sys.path.insert(0, str(project_root))
        import Titanic
        
        # Try running the Titanic project
        try:
            Titanic.main()
        except st.StreamlitAPIException as e:
            if "set_page_config" in str(e):
                # Ignore streamlit page config error
                pass
            else:
                raise e
    except ImportError:
        st.error("Missing required dependencies. Installing...")
        try:
            import subprocess
            subprocess.run([sys.executable, "-m", "pip", "install", "scikit-learn", "pandas", "seaborn", "matplotlib"])
            st.info("Dependencies installed. Please relaunch the project.")
        except Exception as install_error:
            st.error(f"Error installing dependencies: {str(install_error)}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please contact support if the error persists.")

def show_solitaire_project():
    try:
        from modules import solitairepredict
        solitairepredict.run()
    except Exception as e:
        st.error(f"Error loading Solitaire project: {str(e)}")
        st.info("Please make sure all dependencies are installed")

def show_deep_learning_project():
    try:
        # Import deep learning module from project root
        sys.path.insert(0, str(project_root))
        import deep_learning
        
        # Try running the deep learning project
        try:
            deep_learning.main()
        except st.StreamlitAPIException as e:
            if "set_page_config" in str(e):
                # Ignore streamlit page config error
                pass
            else:
                raise e
    except ImportError:
        st.error("Missing required dependencies. Installing...")
        try:
            import subprocess
            subprocess.run([sys.executable, "-m", "pip", "install", "tensorflow pandas numpy plotly scikit-learn"])
            st.info("Dependencies installed. Please relaunch the project.")
        except Exception as install_error:
            st.error(f"Error installing dependencies: {str(install_error)}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please contact support if the error persists.")

def show_air_quality_project():
    try:
        # Import air quality module from project root
        sys.path.insert(0, str(project_root))
        import air_quality
        
        # Try running the air quality project
        try:
            air_quality.main()
        except st.StreamlitAPIException as e:
            if "set_page_config" in str(e):
                # Ignore streamlit page config error
                pass
            else:
                raise e
    except ImportError:
        st.error("Missing required dependencies. Installing...")
        try:
            import subprocess
            subprocess.run([sys.executable, "-m", "pip", "install", "pandas numpy plotly scikit-learn"])
            st.info("Dependencies installed. Please relaunch the project.")
        except Exception as install_error:
            st.error(f"Error installing dependencies: {str(install_error)}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please contact support if the error persists.")

def show_aitherapist_project():
    try:
        # Import AItherapist module from project root
        sys.path.insert(0, str(project_root))
        import AItherapist
        
        # Try running the AItherapist project
        try:
            AItherapist.main()
        except st.StreamlitAPIException as e:
            if "set_page_config" in str(e):
                # Ignore streamlit page config error
                pass
            else:
                raise e
    except ImportError:
        st.error("Missing required dependencies. Installing...")
        try:
            import subprocess
            subprocess.run([sys.executable, "-m", "pip", "install", "gradio python-dotenv google-generativeai"])
            st.info("Dependencies installed. Please relaunch the project.")
        except Exception as install_error:
            st.error(f"Error installing dependencies: {str(install_error)}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please contact support if the error persists.")

def run():
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .project-card {
        background-color: #1E1E1E;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border: 1px solid #333;
        height: 100%;
    }
    .project-card:hover {
        border-color: #4CAF50;
        transform: translateY(-2px);
        transition: all 0.3s ease;
    }
    .main-header {
        margin-bottom: 2rem;
        text-align: center;
        padding: 1rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #1E1E1E 0%, #2C2C2C 100%);
    }
    </style>
    """, unsafe_allow_html=True)

    # Title section
    st.markdown("""
        <div class='main-header'>
            <h1>🤖 Machine Learning Projects Hub</h1>
            <p>Select a project to explore</p>
        </div>
    """, unsafe_allow_html=True)

    # Project selection interface
    col1, col2 = st.columns(2)
    
    # First row
    with col1:
        st.markdown("""
        <div class='project-card'>
        <h3>🚢 Titanic Survival Prediction</h3>
        <p>Predict passenger survival using machine learning.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Titanic Project", key="btn_titanic"):
            st.session_state.clear()
            show_titanic_project()
    
    with col2:
        st.markdown("""
        <div class='project-card'>
        <h3>🎮 Solitaire Game Analysis</h3>
        <p>Analyze solitaire game patterns and predict outcomes.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Solitaire Analysis", key="btn_solitaire"):
            st.session_state.clear()
            show_solitaire_project()
    
    # Second row
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("""
        <div class='project-card'>
        <h3>🧠 Deep Learning Project</h3>
        <p>Explore deep neural networks for advanced predictions.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Deep Learning", key="btn_deep_learning"):
            st.session_state.clear()
            show_deep_learning_project()
    
    with col4:
        st.markdown("""
        <div class='project-card'>
        <h3>🌬️ Air Quality Analysis</h3>
        <p>Analyze and predict air quality health impacts.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Air Quality", key="btn_air_quality"):
            st.session_state.clear()
            show_air_quality_project()
            
    # Third row
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown("""
        <div class='project-card'>
        <h3>🤖 AI Therapist</h3>
        <p>Intelligent therapeutic conversations powered by AI.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch AI Therapist", key="btn_aitherapist"):
            st.session_state.clear()
            show_aitherapist_project()

if __name__ == "__main__":
    run()
