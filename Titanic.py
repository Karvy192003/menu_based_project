import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix, accuracy_score
import uuid

def main():
    try:
        st.set_page_config(
            page_title="Titanic Fate Forecaster",
            page_icon="🚢",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    except:
        pass  # Page config might already be set
    
    # Apply custom CSS styling
    apply_custom_css()
    
    # Clear any existing session state for this project
    for key in list(st.session_state.keys()):
        if key.startswith('titanic_'):
            del st.session_state[key]

    # Initialize session state for unique artifact IDs
    if 'artifact_id' not in st.session_state:
        st.session_state.artifact_id = str(uuid.uuid4())

    # Ensure the dataset exists and load it
    try:
        if not os.path.exists('Copy of Titanic-Dataset.csv'):
            st.error("Dataset not found. Please make sure 'Copy of Titanic-Dataset.csv' exists in the project directory.")
            return

        dataset = load_data()
        if dataset is None:
            return
            
        # Set up the model and interface
        setup_and_run_interface(dataset)
        
    except Exception as e:
        st.error(f"Error in main: {str(e)}")
        st.info("Please contact support if the error persists.")

def apply_custom_css():
    """Apply custom CSS styling for the Streamlit interface"""
    st.markdown("""
    <style>
        .main {
            background: linear-gradient(135deg, #1E1E1E 0%, #2C2C2C 100%);
            color: #FFFFFF;
            font-family: 'Arial', sans-serif;
        }
        .stButton>button {
            background: linear-gradient(45deg, #4CAF50, #66BB6A);
            color: white;
            border-radius: 10px;
            border: none;
            padding: 12px 24px;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        }
        .stButton>button:hover {
            background: linear-gradient(45deg, #45A049, #5C9B5E);
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.4);
        }
        .stTextInput>div>input, .stNumberInput>div>input, .stSelectbox>div>select {
            background-color: #2D2D2D;
            color: #FFFFFF;
            border-radius: 10px;
            border: 1px solid #555555;
            padding: 10px;
            transition: border-color 0.3s ease;
        }
        .stTextInput>div>input:focus, .stNumberInput>div>input:focus, .stSelectbox>div>select:focus {
            border-color: #4CAF50;
            box-shadow: 0 0 8px rgba(76, 175, 80, 0.5);
        }
        .stMetric {
            background: #2D2D2D;
            border-radius: 10px;
            padding: 15px;
            transition: transform 0.3s ease;
        }
        .stMetric:hover {
            transform: scale(1.05);
        }
        .stDataFrame {
            background: #2D2D2D;
            border-radius: 10px;
            padding: 10px;
        }
        h1, h2, h3 {
            color: #4CAF50;
            font-family: 'Arial', sans-serif;
            animation: fadeIn 1s ease-in-out;
        }
        .stSidebar {
            background: linear-gradient(180deg, #262626 0%, #1E1E1E 100%);
            padding: 20px;
            border-right: 1px solid #3A3A3A;
        }
        .stSidebar .stRadio > div {
            background: #2D2D2D;
            border-radius: 8px;
            padding: 10px;
        }
        .stSidebar .stRadio > div > label {
            color: #FFFFFF;
            transition: color 0.3s ease;
        }
        .stSidebar .stRadio > div > label:hover {
            color: #4CAF50;
        }
        @keyframes fadeIn {
            0% { opacity: 0; transform: translateY(-10px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        .content-container {
            animation: slideIn 0.5s ease-in-out;
        }
        @keyframes slideIn {
            0% { opacity: 0; transform: translateX(-20px); }
            100% { opacity: 1; transform: translateX(0); }
        }
    </style>
    """, unsafe_allow_html=True)

def load_data():
    """Load and cache the Titanic dataset"""
    try:
        data = pd.read_csv('Copy of Titanic-Dataset.csv')
        return data
    except FileNotFoundError:
        st.error("Dataset not found: Copy of Titanic-Dataset.csv")
        st.info("Please make sure the dataset file is in the correct location")
        return None
    except Exception as e:
        st.error(f"Error reading dataset: {str(e)}")
        return None

def setup_model(dataset):
    """Set up and train the prediction model"""
    try:
        # Preprocess data
        X = dataset[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Embarked']]
        y = dataset['Survived']

        # Handle missing values
        X = X.copy()
        X['Age'] = X['Age'].fillna(X['Age'].median())
        X['Embarked'] = X['Embarked'].fillna(X['Embarked'].mode()[0])

        # Create preprocessing pipeline
        categorical_features = ['Pclass', 'Sex', 'SibSp', 'Parch', 'Embarked']
        categorical_transformer = OneHotEncoder(drop='first', handle_unknown='ignore')

        preprocessor = ColumnTransformer(
            transformers=[
                ('cat', categorical_transformer, categorical_features),
                ('num', 'passthrough', ['Age'])
            ])

        # Create and train model
        model = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', LogisticRegression(max_iter=1000))
        ])

        # Split data and train
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model.fit(X_train, y_train)

        # Calculate metrics
        y_hat = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_hat) * 100
        cm = confusion_matrix(y_test, y_hat)
        error_rate = (cm[0, 1] + cm[1, 0]) / cm.sum() * 100

        return model, X_test, y_test, accuracy, cm, error_rate
    except Exception as e:
        st.error(f"Error setting up model: {str(e)}")
        return None, None, None, 0, None, 0

def setup_and_run_interface(dataset):
    """Set up and run the main interface"""
    # Set up the model
    model, X_test, y_test, accuracy, cm, error_rate = setup_model(dataset)
    if model is None:
        return

    # Sidebar for navigation
    st.sidebar.title("🚢 Titanic Fate Forecaster")
    st.sidebar.markdown("Navigate through the Titanic dataset and predict passenger fates with precision.")
    page = st.sidebar.radio("Navigate", ["Home", "Dataset", "Model Insights", "Fate Prediction"], 
                        format_func=lambda x: f"📍 {x}", key="page_navigation")

    # Run the appropriate page
    if page == "Home":
        show_home_page(dataset, accuracy)
    elif page == "Dataset":
        show_dataset_page(dataset)
    elif page == "Model Insights":
        show_model_insights_page(cm, accuracy, error_rate)
    elif page == "Fate Prediction":
        show_prediction_page(model)

    # Add footer
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        Developed with ❤️ using Streamlit | Data Source: Titanic Dataset | © 2025 Titanic Fate Forecaster
    </div>
    """, unsafe_allow_html=True)

def show_home_page(dataset, accuracy):
    """Display the home page"""
    st.title("Titanic Fate Forecaster")
    st.markdown("""
    <div class="content-container">
        Welcome to the Titanic Fate Forecaster! Powered by advanced machine learning, this app predicts whether a passenger survived the Titanic disaster based on their characteristics. 
        Navigate using the sidebar to explore the dataset, analyze model performance, or predict survival outcomes.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Passengers", len(dataset))
    with col2:
        st.metric("Survival Rate", f"{dataset['Survived'].mean()*100:.1f}%")
    with col3:
        st.metric("Model Accuracy", f"{accuracy:.1f}%")

def show_dataset_page(dataset):
    """Display the dataset exploration page"""
    st.title("Dataset Explorer")
    st.markdown("""
    <div class="content-container">
        Dive into the Titanic passenger dataset used to train our prediction model. Visualize key trends and statistics.
    </div>
    """, unsafe_allow_html=True)
    
    # Display dataset
    st.subheader("Raw Dataset")
    st.dataframe(dataset, use_container_width=True)
    
    # Basic statistics
    st.subheader("Dataset Statistics")
    st.dataframe(dataset.describe(), use_container_width=True)
    
    # Visualizations
    st.subheader("Data Visualizations")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<h4>Survival by Gender</h4>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.countplot(x='Sex', hue='Survived', data=dataset, ax=ax, palette='Greens')
        format_plot(ax, fig)
        st.pyplot(fig)
    
    with col2:
        st.markdown("<h4>Survival by Class</h4>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.countplot(x='Pclass', hue='Survived', data=dataset, ax=ax, palette='Greens')
        format_plot(ax, fig)
        st.pyplot(fig)
    
    with col3:
        st.markdown("<h4>Survival by Embarkation</h4>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.countplot(x='Embarked', hue='Survived', data=dataset, ax=ax, palette='Greens')
        format_plot(ax, fig)
        st.pyplot(fig)

def format_plot(ax, fig):
    """Format matplotlib plot for dark theme"""
    ax.set_facecolor('#2D2D2D')
    fig.patch.set_facecolor('#1E1E1E')
    ax.tick_params(colors='white')
    ax.set_xlabel(ax.get_xlabel(), color='white')
    ax.set_ylabel(ax.get_ylabel(), color='white')
    plt.legend(title='Survived', labels=['No', 'Yes'])

def show_model_insights_page(cm, accuracy, error_rate):
    """Display the model insights page"""
    st.title("Model Insights")
    st.markdown("""
    <div class="content-container">
        Evaluate the performance of our Logistic Regression model with detailed metrics and visualizations.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Confusion Matrix")
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Greens', ax=ax)
        format_plot(ax, fig)
        st.pyplot(fig)
    
    with col2:
        st.subheader("Performance Metrics")
        st.metric("Accuracy", f"{accuracy:.2f}%")
        st.metric("Error Rate", f"{error_rate:.2f}%")
        st.markdown("""
        <div class="content-container">
            <strong>Confusion Matrix Interpretation:</strong><br>
            - <strong>True Negatives (Top-Left)</strong>: Correctly predicted non-survivors<br>
            - <strong>False Positives (Top-Right)</strong>: Incorrectly predicted as survivors<br>
            - <strong>False Negatives (Bottom-Left)</strong>: Incorrectly predicted as non-survivors<br>
            - <strong>True Positives (Bottom-Right)</strong>: Correctly predicted survivors
        </div>
        """, unsafe_allow_html=True)

def show_prediction_page(model):
    """Display the prediction page"""
    st.title("Predict Passenger Fate")
    st.markdown("""
    <div class="content-container">
        Enter passenger details to forecast their survival probability using our trained model.
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            pclass = st.selectbox("Passenger Class", [1, 2, 3], help="Select the passenger's class (1 = First, 2 = Second, 3 = Third)")
            sex = st.selectbox("Sex", ["male", "female"], help="Select the passenger's gender")
            age = st.number_input("Age", min_value=0.0, max_value=100.0, value=30.0, step=1.0, help="Enter the passenger's age")
        
        with col2:
            sibsp = st.selectbox("Siblings/Spouses Aboard", [0, 1, 2, 3, 4, 5, 8], help="Number of siblings or spouses aboard")
            parch = st.selectbox("Parents/Children Aboard", [0, 1, 2, 3, 4, 5, 6], help="Number of parents or children aboard")
            embarked = st.selectbox("Embarkation Port", ["S", "C", "Q"], help="Port of embarkation (S = Southampton, C = Cherbourg, Q = Queenstown)")
        
        submitted = st.form_submit_button("Predict Fate")
        
        if submitted:
            make_prediction(model, pclass, sex, age, sibsp, parch, embarked)

def make_prediction(model, pclass, sex, age, sibsp, parch, embarked):
    """Make and display a prediction"""
    try:
        # Create input DataFrame
        input_data = pd.DataFrame({
            'Pclass': [pclass],
            'Sex': [sex],
            'Age': [age],
            'SibSp': [sibsp],
            'Parch': [parch],
            'Embarked': [embarked]
        })
        
        # Make prediction
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]
        
        # Display results
        st.markdown("<div class='content-container'>", unsafe_allow_html=True)
        st.subheader("Prediction Result")
        
        if prediction == 1:
            st.success(f"This passenger has a {probability*100:.1f}% chance of surviving!")
        else:
            st.error(f"This passenger has a {probability*100:.1f}% chance of surviving.")
        
        # Display input summary
        st.markdown("<h3>Input Summary</h3>", unsafe_allow_html=True)
        st.write(f"- **Class**: {pclass}")
        st.write(f"- **Sex**: {sex}")
        st.write(f"- **Age**: {age}")
        st.write(f"- **Siblings/Spouses**: {sibsp}")
        st.write(f"- **Parents/Children**: {parch}")
        st.write(f"- **Embarkation Port**: {embarked}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"An error occurred during prediction: {str(e)}")

if __name__ == "__main__":
    main()