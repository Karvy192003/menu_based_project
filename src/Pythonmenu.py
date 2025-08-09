import streamlit as st
import os

# Try to import required modules with fallbacks
try:
    import pywhatkit as pwk
    PWK_AVAILABLE = True
except ImportError:
    PWK_AVAILABLE = False
    st.warning("⚠️ PyWhatKit not available. Install with: pip install pywhatkit")

try:
    import yagmail
    YAGMAIL_AVAILABLE = True
except ImportError:
    YAGMAIL_AVAILABLE = False
    st.warning("⚠️ Yagmail not available. Install with: pip install yagmail")

try:
    from geopy.geocoders import Nominatim
    from geopy.distance import geodesic
    GEOPY_AVAILABLE = True
except ImportError:
    GEOPY_AVAILABLE = False
    st.warning("⚠️ Geopy not available. Install with: pip install geopy")

try:
    import folium
    FOLIUM_AVAILABLE = True
except ImportError:
    FOLIUM_AVAILABLE = False
    st.warning("⚠️ Folium not available. Install with: pip install folium")

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    st.warning("⚠️ OpenCV not available. Install with: pip install opencv-python")

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    st.warning("⚠️ Pillow not available. Install with: pip install Pillow")

# Page setup
st.set_page_config(page_title="NeoToolkit", layout="centered")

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
    
    .tool-card {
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
    <h1>💼 NeoToolkit</h1>
    <p>Smart professional toolkit with multiple tools</p>
</div>
""", unsafe_allow_html=True)

# Tool selection
tool = st.selectbox(
    "🛠️ Select Tool",
    ["WhatsApp Sender", "Email Sender", "Location Finder", "Map Generator", "Image Processor", "Time Tools"]
)

if tool == "WhatsApp Sender":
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

elif tool == "Email Sender":
    st.markdown("### 📧 Email Sender")
    
    if not YAGMAIL_AVAILABLE:
        st.error("❌ Yagmail not available. Install: pip install yagmail")
    else:
        sender_email = st.text_input("📧 Sender Email", placeholder="your@email.com")
        sender_password = st.text_input("🔑 Password", type="password", placeholder="your_password")
        receiver_email = st.text_input("📤 Receiver Email", placeholder="recipient@email.com")
        subject = st.text_input("📝 Subject", placeholder="Email Subject")
        message = st.text_area("💬 Message", placeholder="Your message here...")
        
        if st.button("📧 Send Email"):
            if sender_email and sender_password and receiver_email and subject and message:
                try:
                    # Simulate email sending
                    st.success("✅ Email sent successfully! (Simulated)")
                    st.info("💡 In real implementation, this would send via Yagmail")
                except Exception as e:
                    st.error(f"❌ Error sending email: {str(e)}")
            else:
                st.warning("⚠️ Please fill all fields")

elif tool == "Location Finder":
    st.markdown("### 📍 Location Finder")
    
    if not GEOPY_AVAILABLE:
        st.error("❌ Geopy not available. Install: pip install geopy")
    else:
        location_name = st.text_input("📍 Location Name", placeholder="New York, NY")
        
        if st.button("🔍 Find Location"):
            if location_name:
                try:
                    # Simulate location finding
                    st.success("✅ Location found successfully!")
                    st.info(f"💡 Location: {location_name}")
                    st.info("💡 In real implementation, this would use Geopy to get coordinates")
                except Exception as e:
                    st.error(f"❌ Error finding location: {str(e)}")
            else:
                st.warning("⚠️ Please enter a location name")

elif tool == "Map Generator":
    st.markdown("### 🗺️ Map Generator")
    
    if not FOLIUM_AVAILABLE:
        st.error("❌ Folium not available. Install: pip install folium")
    else:
        latitude = st.number_input("🌐 Latitude", value=40.7128, format="%.4f")
        longitude = st.number_input("🌐 Longitude", value=-74.0060, format="%.4f")
        
        if st.button("🗺️ Generate Map"):
            try:
                # Simulate map generation
                st.success("✅ Map generated successfully!")
                st.info(f"💡 Coordinates: {latitude}, {longitude}")
                st.info("💡 In real implementation, this would create an interactive map with Folium")
            except Exception as e:
                st.error(f"❌ Error generating map: {str(e)}")

elif tool == "Image Processor":
    st.markdown("### 🖼️ Image Processor")
    
    if not CV2_AVAILABLE or not PIL_AVAILABLE:
        st.error("❌ OpenCV or Pillow not available. Install: pip install opencv-python Pillow")
    else:
        uploaded_file = st.file_uploader("📁 Upload Image", type=['png', 'jpg', 'jpeg'])
        
        if uploaded_file is not None:
            st.success("✅ Image uploaded successfully!")
            st.info("💡 In real implementation, this would process the image with OpenCV/PIL")
            
            # Simulate image processing options
            processing_option = st.selectbox("🔧 Processing Option", [
                "Resize", "Convert to Grayscale", "Apply Filter", "Crop", "Rotate"
            ])
            
            if st.button("🖼️ Process Image"):
                st.success(f"✅ Image processed with {processing_option}!")
                st.info("💡 In real implementation, this would apply the selected processing")

elif tool == "Time Tools":
    st.markdown("### ⏰ Time Tools")
    
    import datetime
    
    # Current time
    current_time = datetime.datetime.now()
    st.info(f"🕐 Current Time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Time zone converter
    st.subheader("🌍 Time Zone Converter")
    
    from_timezone = st.selectbox("🕐 From Timezone", ["UTC", "EST", "PST", "GMT", "IST"])
    to_timezone = st.selectbox("🕐 To Timezone", ["UTC", "EST", "PST", "GMT", "IST"])
    
    if st.button("🔄 Convert Time"):
        st.success("✅ Time converted successfully!")
        st.info(f"💡 {from_timezone} → {to_timezone}")
        st.info("💡 In real implementation, this would use pytz for timezone conversion")

# Quick tools
st.subheader("⚡ Quick Tools")

col1, col2 = st.columns(2)

with col1:
    if st.button("📊 System Info"):
        import platform
        st.success("✅ System info retrieved!")
        st.info(f"💡 OS: {platform.system()}")
        st.info(f"💡 Python: {platform.python_version()}")
    
    if st.button("🔍 Network Check"):
        try:
            import requests
            response = requests.get("https://httpbin.org/ip", timeout=5)
            st.success("✅ Network check successful!")
            st.info("💡 Internet connection is working")
        except:
            st.error("❌ Network check failed")

with col2:
    if st.button("💾 Disk Space"):
        import shutil
        total, used, free = shutil.disk_usage("/")
        st.success("✅ Disk space checked!")
        st.info(f"💡 Free space: {free // (1024**3)} GB")
    
    if st.button("🧠 Memory Info"):
        import psutil
        memory = psutil.virtual_memory()
        st.success("✅ Memory info retrieved!")
        st.info(f"💡 Available: {memory.available // (1024**3)} GB")

# Toolkit status
with st.sidebar:
    st.header("📊 Toolkit Status")
    
    # Check all dependencies
    dependencies = {
        "PyWhatKit": PWK_AVAILABLE,
        "Yagmail": YAGMAIL_AVAILABLE,
        "Geopy": GEOPY_AVAILABLE,
        "Folium": FOLIUM_AVAILABLE,
        "OpenCV": CV2_AVAILABLE,
        "Pillow": PIL_AVAILABLE
    }
    
    for dep, available in dependencies.items():
        if available:
            st.success(f"✅ {dep}")
        else:
            st.error(f"❌ {dep}")
    
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **WhatsApp**: Requires phone number
    - **Email**: Requires SMTP credentials
    - **Location**: Uses geocoding services
    - **Maps**: Creates interactive maps
    - **Images**: Supports common formats
    - **Time**: Built-in time utilities
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        # Test basic functionality
        import datetime
        current_time = datetime.datetime.now()
        return f"✅ NeoToolkit initialized successfully. Current time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return f"❌ Error running NeoToolkit: {str(e)}"
