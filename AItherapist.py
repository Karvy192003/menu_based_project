import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

def initialize_gemini():
    """Initialize Gemini API with proper error handling"""
    try:
        # Load environment variables
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key:
            st.error("API key not found. Please set GOOGLE_API_KEY in your .env file.")
            return None
            
        # Configure Gemini
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Test the connection
        response = model.generate_content("Test")
        if not response.text:
            st.error("Could not connect to Gemini API. Please check your API key and internet connection.")
            return None
            
        return model
        
    except Exception as e:
        st.error(f"Error initializing Gemini: {str(e)}")
        return None

def main():
    try:
        st.set_page_config(
            page_title="AI Therapist",
            page_icon="🤖",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    except:
        pass  # Page config might already be set
    
    # Initialize session state for chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
        
    # Initialize the model
    model = initialize_gemini()
    if not model:
        st.warning("Please ensure you have set up the GOOGLE_API_KEY in your .env file.")
        return
        
    # Add custom CSS for styling
    st.markdown("""
        <style>
        /* General styling */
        .stApp {
            background-color: #0F172A;
            color: #F1F5F9;
        }
        .main-title {
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #1E2828 0%, #2C3333 100%);
            border-radius: 15px;
            margin-bottom: 30px;
        }
        .stTextInput textarea {
            background-color: #2C3333 !important;
            border: 1px solid #4CAF50 !important;
            color: #E0E0E0 !important;
        }
        .stButton>button {
            background: linear-gradient(135deg, #4CAF50 0%, #388E3C 100%);
            color: white;
            border: none;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background: linear-gradient(135deg, #388E3C 0%, #2E7D32 100%);
            transform: translateY(-2px);
        }
        </style>
    """, unsafe_allow_html=True)

    # Title and description
    st.markdown("""
        <div class="main-title">
            <h1>🧠 MindHeal AI Therapist</h1>
            <p>A safe space for therapeutic conversation and emotional support.</p>
        </div>
    """, unsafe_allow_html=True)

    # Chat interface
    user_input = st.text_area(
        "Your Message",
        placeholder="Share your thoughts and feelings...",
        height=100,
        key="user_input"
    )

    col1, col2 = st.columns([3, 1])
    with col1:
        send = st.button("Send 🧠", use_container_width=True, key="send_button")
    with col2:
        clear = st.button("Clear Chat 🗑️", use_container_width=True, key="clear_button")

    if clear:
        st.session_state.chat_history = []
        st.experimental_rerun()

    if send and user_input:
        response = therapy_chat(model, user_input)
        if response:
            st.session_state.user_input = ""  # Clear the input
            st.experimental_rerun()

    # Display chat history
    st.markdown("### 💬 Conversation History")
    display_chat_history()

    # Footer
    st.markdown("""
        <div style='text-align: center; margin-top: 30px; padding: 20px; background: rgba(0,0,0,0.2); border-radius: 10px;'>
            <p>Built with ❤️ using Streamlit and Google's Gemini AI</p>
            <p>Remember: This is an AI assistant and not a replacement for professional mental health support.</p>
        </div>
    """, unsafe_allow_html=True)

def therapy_chat(model, user_input):
    """Process user input and generate therapeutic response"""
    if not user_input.strip():
        return
        
    # Add user message to chat history
    st.session_state.chat_history.append(("user", user_input))

    # Generate prompt
    prompt = f"""
You are a compassionate AI therapist named MindHeal.

Step 1: Detect the emotion in the user's message (like anxiety, sadness, overwhelm, loneliness, etc.).
Step 2: Respond in the following format:

**Detected Emotion:** <emotion word>

**🧠 THERAPEUTIC RESPONSE:**
[Validate user's emotions and offer human-like compassion and CBT-based therapy.]

**💡 DAILY WELLNESS TIPS:**
[List 4–5 short, helpful wellness tips like journaling, breathing, etc.]
"""

    try:
        # Get AI response
        response = model.generate_content([prompt, user_input]).text
        st.session_state.chat_history.append(("ai", response))
        return response
    except Exception as e:
        st.error(f"Error generating response: {str(e)}")
        return None

def display_chat_history():
    """Display the chat history with styling"""
    for sender, msg in st.session_state.chat_history:
        if sender == "user":
            st.markdown(f"""
                <div style='
                    background-color: #2C3333;
                    padding: 10px;
                    border-radius: 10px;
                    margin: 5px 0;
                    border-left: 5px solid #4CAF50;
                '>
                    🧍‍♀️ <b>You:</b><br>{msg}
                </div>
            """, unsafe_allow_html=True)
        else:
            msg = msg.replace("**", "")
            st.markdown(f"""
                <div style='
                    background-color: #1E2828;
                    padding: 10px;
                    border-radius: 10px;
                    margin: 5px 0;
                    border-left: 5px solid #2196F3;
                '>
                    🤖 <b>MindHeal:</b><br>{msg}
                </div>
            """, unsafe_allow_html=True)
if __name__ == "__main__":
    main()
