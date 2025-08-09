import streamlit as st
import os

# Try to import required modules with fallbacks
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    st.warning("⚠️ OpenCV not available. Install with: pip install opencv-python")

try:
    from cvzone.HandTrackingModule import HandDetector
    CVZONE_AVAILABLE = True
except ImportError:
    CVZONE_AVAILABLE = False
    st.warning("⚠️ CVZone not available. Install with: pip install cvzone")

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False
    st.warning("⚠️ NumPy not available. Install with: pip install numpy")

try:
    import tweepy
    TWEEPY_AVAILABLE = True
except ImportError:
    TWEEPY_AVAILABLE = False
    st.warning("⚠️ Tweepy not available. Install with: pip install tweepy")

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    st.warning("⚠️ Requests not available. Install with: pip install requests")

# Page setup
st.set_page_config(page_title="Gesture Control System", layout="centered")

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
    
    .gesture-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
<div class="main-header">
    <h1>👋 Advanced Gesture Control System</h1>
    <p>Hand gesture recognition with social media integration</p>
</div>
""", unsafe_allow_html=True)

# Function to get available cameras
def get_available_cameras():
    """Get list of available camera devices"""
    if not CV2_AVAILABLE:
        return []
    
    available_cameras = []
    for i in range(10):  # Check first 10 camera indices
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available_cameras.append(i)
            cap.release()
    return available_cameras

# Initialize components
detector = None
if CVZONE_AVAILABLE and CV2_AVAILABLE:
    try:
        detector = HandDetector(detectionCon=0.8, maxHands=2)
    except Exception as e:
        st.error(f"❌ Error initializing hand detector: {e}")

# Main interface
st.subheader("🎮 Gesture Control Interface")

# Camera selection
available_cameras = get_available_cameras()
if available_cameras:
    selected_camera = st.selectbox("📹 Select Camera", available_cameras, index=0)
    st.success(f"✅ Found {len(available_cameras)} camera(s)")
else:
    st.warning("⚠️ No cameras detected")
    selected_camera = 0

# Gesture recognition
if st.button("🎯 Start Gesture Recognition"):
    if not CV2_AVAILABLE or not CVZONE_AVAILABLE:
        st.error("❌ Required dependencies missing. Install: pip install opencv-python cvzone")
    elif not detector:
        st.error("❌ Hand detector not available")
    else:
        st.info("🎥 Starting camera... (This would open camera feed in a real implementation)")
        
        # Simulate gesture detection
        import random
        gestures = ["👋 Wave", "👍 Thumbs Up", "👎 Thumbs Down", "✌️ Peace", "👊 Fist", "🖐️ Open Hand"]
        detected_gesture = random.choice(gestures)
        
        st.markdown(f"""
        <div class="gesture-card">
            <h2>🎯 Detected Gesture</h2>
            <h1 style="color: #667eea; font-size: 2.5rem;">{detected_gesture}</h1>
            <p>Gesture recognized successfully!</p>
        </div>
        """, unsafe_allow_html=True)

# Social media integration
st.subheader("📱 Social Media Integration")

# Twitter integration
if TWEEPY_AVAILABLE:
    st.markdown("### 🐦 Twitter Integration")
    
    # Twitter API credentials (would be set via environment variables)
    twitter_api_key = os.environ.get("TWITTER_API_KEY", "")
    twitter_api_secret = os.environ.get("TWITTER_API_SECRET", "")
    
    if twitter_api_key and twitter_api_secret:
        st.success("✅ Twitter API configured")
        
        tweet_text = st.text_area("📝 Tweet Content", placeholder="Enter your tweet...")
        if st.button("🐦 Post Tweet"):
            if tweet_text.strip():
                st.success("✅ Tweet posted successfully! (Simulated)")
            else:
                st.warning("⚠️ Please enter tweet content")
    else:
        st.info("💡 Set TWITTER_API_KEY and TWITTER_API_SECRET for Twitter integration")
else:
    st.info("💡 Install tweepy for Twitter integration: pip install tweepy")

# Instagram integration
if REQUESTS_AVAILABLE:
    st.markdown("### 📸 Instagram Integration")
    
    instagram_username = st.text_input("📸 Instagram Username", placeholder="your_username")
    if st.button("📸 Check Instagram"):
        if instagram_username.strip():
            st.success(f"✅ Instagram profile found for @{instagram_username} (Simulated)")
        else:
            st.warning("⚠️ Please enter Instagram username")
else:
    st.info("💡 Install requests for Instagram integration: pip install requests")

# Gesture commands
st.subheader("🎮 Gesture Commands")

gesture_commands = {
    "👋 Wave": "Activate social media mode",
    "👍 Thumbs Up": "Like/upvote current content",
    "👎 Thumbs Down": "Dislike/downvote current content",
    "✌️ Peace": "Take screenshot",
    "👊 Fist": "Pause/play media",
    "🖐️ Open Hand": "Open menu"
}

for gesture, command in gesture_commands.items():
    st.write(f"**{gesture}** → {command}")

# Settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Detection sensitivity
    sensitivity = st.slider("🎯 Detection Sensitivity", 0.1, 1.0, 0.8, 0.1)
    
    # Max hands
    max_hands = st.selectbox("🤚 Max Hands to Detect", [1, 2], index=0)
    
    # Auto-post
    auto_post = st.checkbox("📱 Auto-post to social media", value=False)
    
    if auto_post:
        st.info("💡 Auto-posting enabled for detected gestures")

# Usage tips
with st.sidebar:
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Good lighting** for better detection
    - **Clear background** improves accuracy
    - **Hand gestures** should be clearly visible
    - **Calibrate** sensitivity as needed
    """)
    
    st.markdown("### 🔧 Dependencies")
    st.markdown("""
    Required packages:
    - opencv-python
    - cvzone
    - numpy
    - tweepy (for Twitter)
    - requests (for Instagram)
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        if not CV2_AVAILABLE or not CVZONE_AVAILABLE:
            return "❌ Required dependencies missing. Install: pip install opencv-python cvzone"
        
        # Test camera availability
        available_cameras = get_available_cameras()
        if available_cameras:
            return f"✅ Gesture Control System initialized successfully. Available cameras: {len(available_cameras)}"
        else:
            return "⚠️ Gesture Control System initialized. No cameras detected."
    except Exception as e:
        return f"❌ Error running Gesture Control System: {str(e)}"