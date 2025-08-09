import streamlit as st
import os

# Try to import required modules with fallbacks
try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    st.warning("⚠️ yfinance not available. Install with: pip install yfinance")

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    st.warning("⚠️ Requests not available. Install with: pip install requests")

try:
    from bs4 import BeautifulSoup
    BS4_AVAILABLE = True
except ImportError:
    BS4_AVAILABLE = False
    st.warning("⚠️ BeautifulSoup not available. Install with: pip install beautifulsoup4")

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    st.warning("⚠️ Google Generative AI not available. Install with: pip install google-generativeai")

# Configure Gemini with environment variable
api_key = os.environ.get("GOOGLE_API_KEY", "your_api_key_here")

if not api_key or api_key == "your_api_key_here":
    st.warning("⚠️ GOOGLE_API_KEY not set. Please set the environment variable for full functionality.")
    api_key = "placeholder_key"

model = None
if GEMINI_AVAILABLE:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("models/gemini-1.5-flash-latest")
        
        # Test the model
        test_response = model.generate_content("Hello")
        if not test_response.text:
            raise Exception("Model not responding properly")
            
    except Exception as e:
        st.error(f"❌ Error configuring Gemini: {e}")
        st.info("💡 Please check your GOOGLE_API_KEY and internet connection.")
        
        # Create a fallback model
        class FallbackModel:
            def generate_content(self, prompt):
                class Response:
                    def __init__(self, text):
                        self.text = text
                return Response("❌ API Error: Please check your GOOGLE_API_KEY configuration.")

        model = FallbackModel()

# Page setup
st.set_page_config(page_title="IntelliTrader Pro", layout="centered")

# Custom CSS
st.markdown("""
<style>
    .stButton > button {
        background-color: #4CAF50;
        color: white;
        border: none;
        padding: 10px 20px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        margin: 4px 2px;
        cursor: pointer;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #45a049;
        transform: scale(1.05);
    }
    
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 4px solid #4CAF50;
    }
    
    .success-metric {
        border-left-color: #4CAF50;
    }
    
    .warning-metric {
        border-left-color: #FF9800;
    }
    
    .danger-metric {
        border-left-color: #f44336;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("📊 IntelliTrader Pro")
st.markdown("### Advanced Business Intelligence & Market Analysis Platform")

# Sidebar
st.sidebar.header("🔧 Configuration")
analysis_type = st.sidebar.selectbox(
    "Select Analysis Type",
    ["Stock Analysis", "Market News", "Business Intelligence", "AI Insights"]
)

# Main content
if analysis_type == "Stock Analysis":
    st.header("📈 Stock Market Analysis")
    
    if not YFINANCE_AVAILABLE:
        st.error("❌ yfinance not available. Install with: pip install yfinance")
    else:
        symbol = st.text_input("Enter Stock Symbol (e.g., AAPL, GOOGL, MSFT):", "AAPL")
        
        if st.button("📊 Analyze Stock"):
            try:
                stock = yf.Ticker(symbol)
                info = stock.info
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Current Price", f"${info.get('currentPrice', 'N/A')}")
                    st.metric("Market Cap", f"${info.get('marketCap', 0):,}")
                
                with col2:
                    st.metric("52 Week High", f"${info.get('fiftyTwoWeekHigh', 'N/A')}")
                    st.metric("52 Week Low", f"${info.get('fiftyTwoWeekLow', 'N/A')}")
                
                with col3:
                    st.metric("P/E Ratio", f"{info.get('trailingPE', 'N/A')}")
                    st.metric("Volume", f"{info.get('volume', 0):,}")
                
                # Stock chart
                hist = stock.history(period="1y")
                st.line_chart(hist['Close'])
                
            except Exception as e:
                st.error(f"❌ Error analyzing stock: {str(e)}")

elif analysis_type == "Market News":
    st.header("📰 Market News Analysis")
    
    if not REQUESTS_AVAILABLE or not BS4_AVAILABLE:
        st.error("❌ Required dependencies missing. Install: pip install requests beautifulsoup4")
    else:
        if st.button("📰 Fetch Latest News"):
            try:
                # Fetch financial news
                url = "https://www.reuters.com/markets/finance"
                response = requests.get(url, timeout=10)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract headlines (simplified)
                headlines = []
                for headline in soup.find_all('h3', limit=10):
                    if headline.text.strip():
                        headlines.append(headline.text.strip())
                
                if headlines:
                    st.success(f"✅ Found {len(headlines)} headlines")
                    for i, headline in enumerate(headlines, 1):
                        st.write(f"{i}. {headline}")
                else:
                    st.warning("⚠️ No headlines found")
                    
            except Exception as e:
                st.error(f"❌ Error fetching news: {str(e)}")

elif analysis_type == "Business Intelligence":
    st.header("🧠 Business Intelligence")
    
    if not model:
        st.error("❌ AI model not available. Please check GOOGLE_API_KEY configuration.")
    else:
        business_query = st.text_area("Enter your business question:", 
                                    placeholder="Analyze the impact of inflation on tech stocks...")
        
        if st.button("🤖 Get AI Analysis"):
            if business_query.strip():
                try:
                    with st.spinner("🤖 AI is analyzing..."):
                        response = model.generate_content(business_query)
                        st.success("✅ Analysis Complete")
                        st.write(response.text)
                except Exception as e:
                    st.error(f"❌ Error getting AI analysis: {str(e)}")
            else:
                st.warning("⚠️ Please enter a business question")

elif analysis_type == "AI Insights":
    st.header("🤖 AI-Powered Market Insights")
    
    if not model:
        st.error("❌ AI model not available. Please check GOOGLE_API_KEY configuration.")
    else:
        insight_type = st.selectbox("Select Insight Type", 
                                  ["Market Trends", "Risk Analysis", "Investment Strategy", "Economic Outlook"])
        
        if st.button("🔮 Generate AI Insights"):
            try:
                prompts = {
                    "Market Trends": "Analyze current market trends and provide actionable insights for investors",
                    "Risk Analysis": "What are the major risks facing the market today and how should investors prepare?",
                    "Investment Strategy": "Provide a comprehensive investment strategy for the current market conditions",
                    "Economic Outlook": "What is the economic outlook for the next 6 months and its impact on markets?"
                }
                
                with st.spinner("🤖 Generating insights..."):
                    response = model.generate_content(prompts[insight_type])
                    st.success("✅ Insights Generated")
                    st.write(response.text)
                    
            except Exception as e:
                st.error(f"❌ Error generating insights: {str(e)}")

# API Status indicator
if api_key == "placeholder_key":
    st.sidebar.error("🔴 API Key: Not configured")
else:
    st.sidebar.success("🟢 API Key: Configured")

# Usage tips
with st.sidebar:
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Stock Analysis**: Enter valid stock symbols
    - **Market News**: Get latest financial headlines
    - **Business Intelligence**: Ask specific business questions
    - **AI Insights**: Get AI-powered market analysis
    """)
    
    st.markdown("### 🔧 API Configuration")
    st.markdown("""
    Set your GOOGLE_API_KEY environment variable:
    ```bash
    export GOOGLE_API_KEY=your_api_key_here
    ```
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        if not GEMINI_AVAILABLE:
            return "❌ Google Generative AI not available. Install: pip install google-generativeai"
        
        if not model:
            return "❌ AI model not available. Please check GOOGLE_API_KEY configuration."
        
        # Test the model with a simple prompt
        test_response = model.generate_content("Hello")
        if test_response.text:
            return f"✅ IntelliTrader Pro initialized successfully. Test response: {test_response.text[:50]}..."
        else:
            return "❌ IntelliTrader Pro model not responding properly"
    except Exception as e:
        return f"❌ Error running IntelliTrader Pro: {str(e)}"