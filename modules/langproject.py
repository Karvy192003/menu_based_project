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
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False
    st.warning("⚠️ Plotly not available. Install with: pip install plotly")

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    st.warning("⚠️ LangChain not available. Install with: pip install langchain-google-genai")

# -------------------- CONFIG --------------------
st.set_page_config(page_title="PropGuard AI", page_icon="🔒", layout="centered")

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Check for API key
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    st.warning("⚠️ GOOGLE_API_KEY not set. Please set the environment variable for full functionality.")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
.output-box {
    background-color: #075E54;
    border-radius: 15px;
    padding: 15px;
    margin-top: 20px;
    font-family: monospace;
    color: white;
    border: 1px solid #064c45;
    box-shadow: 0 0 8px rgba(7, 94, 84, 0.5);
}
.map-container {
    background-color: #000000;
    padding: 15px;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0 0 8px rgba(255,255,255,0.1);
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("<h1 style='text-align:center; color:#2E8B57;'>🔒 PropGuard AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Detect scams in property listings • Validate rent • See location</p>", unsafe_allow_html=True)
st.markdown("---")

# -------------------- API KEYS --------------------
gemini_api_key = os.environ.get("GOOGLE_API_KEY", "your key")

if not gemini_api_key or gemini_api_key == "your key":
    st.warning("⚠️ Please provide your GOOGLE_API_KEY environment variable.")
    st.info("💡 Set GOOGLE_API_KEY environment variable for full functionality.")
    gemini_api_key = "placeholder_key"

# -------------------- LLM SETUP --------------------
llm = None
detection_chain = None
expert_chain = None

if LANGCHAIN_AVAILABLE:
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=gemini_api_key, temperature=0.3)
        
        # Test the model
        test_response = llm.invoke("Hello")
        if not test_response.content:
            raise Exception("Model not responding properly")
            
    except Exception as e:
        st.error(f"❌ Error configuring LLM: {e}")
        st.info("💡 Please check your GOOGLE_API_KEY and internet connection.")
        
        # Create a fallback LLM
        class FallbackLLM:
            def invoke(self, prompt):
                class Response:
                    def __init__(self, content):
                        self.content = content
                return Response("❌ API Error: Please check your GOOGLE_API_KEY configuration.")
        
        llm = FallbackLLM()

# -------------------- PROMPTS --------------------
detection_template = """
You are a real estate scam detection assistant.

Analyze the listing below and provide:
1. Scam Probability (percentage)
2. Top 3 reasons for your judgment
3. Red Flags
4. Tips to avoid scams

Description: {desc}
Rent: ₹{price}
Location: {location}

Output format:
Scam Probability: xx%
Reasons:
1. ...
2. ...
3. ...
Red Flags:
- ...
Tips:
- ...
"""

expert_template = """
You're a real estate scam expert. Answer the following user question accurately in detail:

Question: {user_input}
"""

# -------------------- CHAINS SETUP --------------------
if LANGCHAIN_AVAILABLE and llm:
    try:
        detection_prompt = PromptTemplate(
            input_variables=["desc", "price", "location"],
            template=detection_template
        )
        detection_chain = LLMChain(llm=llm, prompt=detection_prompt)

        expert_prompt = PromptTemplate(
            input_variables=["user_input"],
            template=expert_template
        )
        expert_chain = LLMChain(llm=llm, prompt=expert_prompt)
    except Exception as e:
        st.error(f"❌ Error setting up chains: {e}")

# -------------------- MAIN INTERFACE --------------------
tab1, tab2, tab3 = st.tabs(["🔍 Scam Detection", "💬 Expert Q&A", "📊 Rent Validation"])

# -------------------- TAB 1 --------------------
with tab1:
    st.subheader("🔍 Analyze Property Listing")
    
    desc = st.text_area("📝 Property Description", placeholder="Enter the property description...")
    price = st.number_input("💰 Rent Amount (₹)", min_value=1000, max_value=1000000, value=15000)
    location = st.text_input("📍 Location", placeholder="e.g., Bandra West, Mumbai")

    if st.button("🔍 Analyze for Scams"):
        if desc.strip() and location.strip():
            if detection_chain:
                with st.spinner("🤖 AI is analyzing..."):
                    try:
                        response = detection_chain.run({
                            "desc": desc,
                            "price": price,
                            "location": location
                        })
                        formatted_response = response.strip().replace("\n", "<br>")
                        st.success("✅ Analysis Complete:")
                        st.markdown(f"<div class='output-box'>{formatted_response}</div>", unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"❌ Error getting response: {str(e)}")
            else:
                st.error("❌ Detection chain not available. Please check API configuration.")
        else:
            st.warning("⚠️ Please fill in all fields.")

    # Google Maps integration
    if location.strip():
        try:
            map_url = f"https://www.google.com/maps/embed/v1/place?key={gemini_api_key}&q={location.replace(' ', '+')}"
            st.markdown(f"""
            <div class='map-container'>
                <h4 style='color:white;'>📍 Interactive Location Map</h4>
                <iframe width="100%" height="350" frameborder="0" style="border:0; border-radius:15px;"
                src="{map_url}" allowfullscreen></iframe>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"❌ Error loading map: {str(e)}")

        if len(location.strip().split()) < 2:
            st.warning("⚠️ Location seems too vague. Add proper city and area name.")

# -------------------- TAB 2 --------------------
with tab2:
    st.subheader("💬 Ask a Rental Scam Question")
    user_q = st.text_area("🔎 Enter your question")

    if st.button("🧠 Get Expert Advice"):
        if user_q.strip():
            if expert_chain:
                with st.spinner("AI is answering..."):
                    try:
                        response = expert_chain.run({"user_input": user_q})
                        formatted_response = response.strip().replace("\n", "<br>")
                        st.success("✅ Response:")
                        st.markdown(f"<div class='output-box'>{formatted_response}</div>", unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"❌ Error getting response: {str(e)}")
            else:
                st.error("❌ Expert chain not available. Please check API configuration.")
        else:
            st.warning("Type your question first.")

# -------------------- TAB 3 --------------------
with tab3:
    st.subheader("📊 Compare Your Rent with Market Averages")
    city = st.selectbox("📍 Select City", ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Pune"])

    rent_data = {
        "Delhi": 18000,
        "Mumbai": 25000,
        "Bangalore": 20000,
        "Hyderabad": 15000,
        "Pune": 16000
    }

    user_rent = st.number_input("💰 Your Rent (₹)", min_value=1000, max_value=100000, step=500)

    if st.button("📉 Validate Rent"):
        try:
            avg = rent_data[city]
            if user_rent < avg * 0.6:
                st.error("🚩 Too Low — Possible Scam")
            elif user_rent > avg * 1.5:
                st.warning("⚠️ Unusually High Rent")
            else:
                st.success("✅ Rent Looks Reasonable")

            if PLOTLY_AVAILABLE and PANDAS_AVAILABLE:
                df = pd.DataFrame({
                    "Category": ["Your Rent", "Market Difference"],
                    "Amount": [user_rent, abs(avg - user_rent)]
                })

                fig = px.pie(df, names="Category", values="Amount", title="Rent Comparison Pie Chart",
                             color_discrete_sequence=["#2E8B57", "#A9A9A9"])
                st.plotly_chart(fig)

            st.markdown(f"🏙️ **Average Rent in {city}**: ₹{avg}")
        except Exception as e:
            st.error(f"❌ Error validating rent: {str(e)}")

# API Status indicator
if gemini_api_key == "placeholder_key":
    st.sidebar.error("🔴 API Key: Not configured")
else:
    st.sidebar.success("🟢 API Key: Configured")

# Usage tips
with st.sidebar:
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Be detailed** in listing descriptions
    - **Check multiple sources** for rent validation
    - **Verify location** on maps
    - **Ask specific questions** to the expert
    """)
    
    st.markdown("### 🔧 API Configuration")
    st.markdown("""
    Set your GOOGLE_API_KEY environment variable:
    ```bash
    export GOOGLE_API_KEY=your_api_key_here
    ```
    """)

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown("<p style='text-align:center; color:gray;'>🔐 Powered by Gemini + LangChain | Built with ❤️ by PropGuard AI</p>", unsafe_allow_html=True)

def run():
    """Run function for Streamlit integration"""
    try:
        if not LANGCHAIN_AVAILABLE:
            return "❌ LangChain not available. Install: pip install langchain-google-genai"
        
        if not llm:
            return "❌ LLM not available. Please check GOOGLE_API_KEY configuration."
        
        # Test the model with a simple prompt
        test_response = llm.invoke("Hello")
        if test_response.content:
            return f"✅ PropGuard AI initialized successfully. Test response: {test_response.content[:50]}..."
        else:
            return "❌ PropGuard AI model not responding properly"
    except Exception as e:
        return f"❌ Error running PropGuard AI: {str(e)}"