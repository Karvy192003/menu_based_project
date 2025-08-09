import streamlit as st
import os
import datetime
import platform
import shutil
import json
from io import BytesIO

# Modify import checks to avoid GUI-dependent modules
try:
    # Skip pywhatkit import as it requires display
    PWK_AVAILABLE = False
except ImportError:
    PWK_AVAILABLE = False

try:
    import yagmail
    YAGMAIL_AVAILABLE = True
except ImportError:
    YAGMAIL_AVAILABLE = False

try:
    from geopy.geocoders import Nominatim
    from geopy.distance import geodesic
    GEOPY_AVAILABLE = True
except ImportError:
    GEOPY_AVAILABLE = False

try:
    import folium
    from streamlit_folium import st_folium
    FOLIUM_AVAILABLE = True
except ImportError:
    FOLIUM_AVAILABLE = False

try:
    import cv2
    import numpy as np
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

try:
    from PIL import Image, ImageFilter, ImageEnhance
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

try:
    import pytz
    PYTZ_AVAILABLE = True
except ImportError:
    PYTZ_AVAILABLE = False

def simulate_whatsapp_send(phone, message, hour, minute):
    """Simulate WhatsApp sending without actually using pywhatkit"""
    return {
        'status': 'simulated',
        'to': phone,
        'message': message,
        'scheduled_time': f"{hour:02d}:{minute:02d}"
    }

def run():
    # Page setup
    st.set_page_config(
        page_title="NeoToolkit", 
        layout="wide",
        page_icon="💼",
        initial_sidebar_state="expanded"
    )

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
        .success-box {
            background-color: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
        }
        .warning-box {
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            color: #856404;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
        }
    </style>
    """, unsafe_allow_html=True)

    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []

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
        ["WhatsApp Sender", "Email Sender", "Location Finder", "Map Generator", 
        "Image Processor", "Time Tools", "Text Tools", "File Manager"]
    )

    # WhatsApp Sender
    if tool == "WhatsApp Sender":
        st.markdown("### 📱 WhatsApp Sender (Simulation Mode)")
        st.warning("⚠️ Running in simulation mode - messages will not be actually sent")
        
        with st.form("whatsapp_form"):
            phone = st.text_input("📱 Phone Number", placeholder="+1234567890")
            message = st.text_area("💬 Message", placeholder="Your message...")
            
            col1, col2 = st.columns(2)
            with col1:
                hour = st.number_input("Hour (24h)", min_value=0, max_value=23)
            with col2:
                minute = st.number_input("Minute", min_value=0, max_value=59)
            
            submit = st.form_submit_button("📱 Simulate Send")
            
            if submit and phone and message:
                result = simulate_whatsapp_send(phone, message, hour, minute)
                st.success("✅ WhatsApp message simulated!")
                st.info(f"📱 To: {result['to']}")
                st.info(f"💬 Message: {result['message']}")
                st.info(f"⏰ Would be sent at: {result['scheduled_time']}")

    # Email Sender
    elif tool == "Email Sender":
        st.markdown("### 📧 Email Sender")
        
        if not YAGMAIL_AVAILABLE:
            st.error("❌ Yagmail not available. Install with: `pip install yagmail`")
            st.info("💡 This tool simulates email sending functionality")
        
        with st.form("email_form"):
            sender_email = st.text_input("📧 Sender Email", placeholder="your@email.com")
            sender_password = st.text_input("🔑 App Password", type="password", 
                                          help="Use App Password for Gmail, not regular password")
            receiver_email = st.text_input("📤 Receiver Email", placeholder="recipient@email.com")
            subject = st.text_input("📝 Subject", placeholder="Email Subject")
            message = st.text_area("💬 Message", placeholder="Your message here...", height=150)
            
            # File attachment
            attached_file = st.file_uploader("📎 Attach File (optional)", type=['pdf', 'txt', 'docx', 'jpg', 'png'])
            
            submit = st.form_submit_button("📧 Send Email")
            
            if submit:
                if all([sender_email, sender_password, receiver_email, subject, message]):
                    try:
                        if YAGMAIL_AVAILABLE:
                            # Real implementation
                            yag = yagmail.SMTP(sender_email, sender_password)
                            attachments = [attached_file] if attached_file else None
                            yag.send(to=receiver_email, subject=subject, contents=message, attachments=attachments)
                            st.success("✅ Email sent successfully!")
                        else:
                            # Simulation
                            st.success("✅ Email would be sent! (Simulated)")
                            st.info(f"📧 From: {sender_email}")
                            st.info(f"📤 To: {receiver_email}")
                            st.info(f"📝 Subject: {subject}")
                            if attached_file:
                                st.info(f"📎 Attachment: {attached_file.name}")
                    except Exception as e:
                        st.error(f"❌ Error sending email: {str(e)}")
                else:
                    st.warning("⚠️ Please fill all required fields")

    # Location Finder
    elif tool == "Location Finder":
        st.markdown("### 📍 Location Finder")
        
        col1, col2 = st.columns(2)
        
        with col1:
            location_name = st.text_input("📍 Location Name", placeholder="New York, NY")
            
            if st.button("🔍 Find Location"):
                if location_name:
                    try:
                        if GEOPY_AVAILABLE:
                            geolocator = Nominatim(user_agent="neotoolkit")
                            location = geolocator.geocode(location_name)
                            
                            if location:
                                st.success("✅ Location found!")
                                st.info(f"📍 **Address:** {location.address}")
                                st.info(f"🌐 **Coordinates:** {location.latitude:.4f}, {location.longitude:.4f}")
                                
                                # Store in session state for map
                                st.session_state.last_location = {
                                    'name': location_name,
                                    'lat': location.latitude,
                                    'lng': location.longitude,
                                    'address': location.address
                                }
                            else:
                                st.error("❌ Location not found")
                        else:
                            # Simulation
                            st.success("✅ Location found! (Simulated)")
                            st.info(f"📍 Location: {location_name}")
                            st.info("💡 Install geopy for real geocoding: `pip install geopy`")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                else:
                    st.warning("⚠️ Please enter a location name")
        
        with col2:
            st.subheader("📏 Distance Calculator")
            loc1 = st.text_input("🅰️ Location 1", placeholder="Paris, France")
            loc2 = st.text_input("🅱️ Location 2", placeholder="London, UK")
            
            if st.button("📏 Calculate Distance"):
                if loc1 and loc2 and GEOPY_AVAILABLE:
                    try:
                        geolocator = Nominatim(user_agent="neotoolkit")
                        location1 = geolocator.geocode(loc1)
                        location2 = geolocator.geocode(loc2)
                        
                        if location1 and location2:
                            distance = geodesic((location1.latitude, location1.longitude), 
                                              (location2.latitude, location2.longitude)).kilometers
                            st.success(f"✅ Distance: {distance:.2f} km")
                        else:
                            st.error("❌ One or both locations not found")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                else:
                    st.info("💡 Enter two locations and ensure geopy is installed")

    # Map Generator
    elif tool == "Map Generator":
        st.markdown("### 🗺️ Map Generator")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            # Use last found location or default
            if 'last_location' in st.session_state:
                default_lat = st.session_state.last_location['lat']
                default_lng = st.session_state.last_location['lng']
            else:
                default_lat, default_lng = 40.7128, -74.0060
            
            latitude = st.number_input("🌐 Latitude", value=float(default_lat), format="%.6f")
            longitude = st.number_input("🌐 Longitude", value=float(default_lng), format="%.6f")
            zoom_level = st.slider("🔍 Zoom Level", min_value=1, max_value=18, value=10)
            
            map_style = st.selectbox("🎨 Map Style", [
                "OpenStreetMap",
                "CartoDB positron",
                "CartoDB dark_matter",
                "Stamen Terrain"
            ])
            
            if st.button("🗺️ Generate Map"):
                if FOLIUM_AVAILABLE:
                    try:
                        # Create folium map
                        m = folium.Map(
                            location=[latitude, longitude],
                            zoom_start=zoom_level,
                            tiles=map_style
                        )
                        
                        # Add marker
                        folium.Marker(
                            [latitude, longitude],
                            popup=f"Lat: {latitude:.4f}, Lng: {longitude:.4f}",
                            tooltip="Click for coordinates"
                        ).add_to(m)
                        
                        st.session_state.current_map = m
                        st.success("✅ Map generated successfully!")
                        
                    except Exception as e:
                        st.error(f"❌ Error generating map: {str(e)}")
                else:
                    st.error("❌ Folium not available. Install with: `pip install folium streamlit-folium`")
        
        with col2:
            if FOLIUM_AVAILABLE and 'current_map' in st.session_state:
                try:
                    st_folium(st.session_state.current_map, width=700, height=400)
                except:
                    st.info("💡 Interactive map would appear here with folium installed")
            else:
                st.info("💡 Generate a map to see it here")

    # Image Processor
    elif tool == "Image Processor":
        st.markdown("### 🖼️ Image Processor")
        
        uploaded_file = st.file_uploader("📁 Upload Image", type=['png', 'jpg', 'jpeg', 'bmp', 'tiff'])
        
        if uploaded_file is not None:
            if PIL_AVAILABLE:
                try:
                    # Load and display original image
                    image = Image.open(uploaded_file)
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📤 Original Image")
                        st.image(image, use_container_width=True)
                        st.info(f"Size: {image.size[0]} x {image.size[1]} pixels")
                        st.info(f"Mode: {image.mode}")
                    
                    with col2:
                        st.subheader("🔧 Processing Options")
                        
                        processing_option = st.selectbox("Select Processing", [
                            "Resize", "Convert to Grayscale", "Blur", "Sharpen", 
                            "Enhance Brightness", "Enhance Contrast", "Rotate", "Flip"
                        ])
                        
                        processed_image = image.copy()
                        
                        if processing_option == "Resize":
                            width = st.number_input("Width", value=image.size[0], min_value=1)
                            height = st.number_input("Height", value=image.size[1], min_value=1)
                            if st.button("Apply Resize"):
                                processed_image = image.resize((int(width), int(height)))
                        
                        elif processing_option == "Convert to Grayscale":
                            if st.button("Apply Grayscale"):
                                processed_image = image.convert('L')
                        
                        elif processing_option == "Blur":
                            blur_radius = st.slider("Blur Radius", 0.1, 5.0, 1.0)
                            if st.button("Apply Blur"):
                                processed_image = image.filter(ImageFilter.GaussianBlur(blur_radius))
                        
                        elif processing_option == "Sharpen":
                            if st.button("Apply Sharpen"):
                                processed_image = image.filter(ImageFilter.SHARPEN)
                        
                        elif processing_option == "Enhance Brightness":
                            brightness = st.slider("Brightness", 0.1, 2.0, 1.0)
                            if st.button("Apply Brightness"):
                                enhancer = ImageEnhance.Brightness(image)
                                processed_image = enhancer.enhance(brightness)
                        
                        elif processing_option == "Enhance Contrast":
                            contrast = st.slider("Contrast", 0.1, 2.0, 1.0)
                            if st.button("Apply Contrast"):
                                enhancer = ImageEnhance.Contrast(image)
                                processed_image = enhancer.enhance(contrast)
                        
                        elif processing_option == "Rotate":
                            angle = st.number_input("Rotation Angle (degrees)", value=0)
                            if st.button("Apply Rotation"):
                                processed_image = image.rotate(angle, expand=True)
                        
                        elif processing_option == "Flip":
                            flip_type = st.selectbox("Flip Type", ["Horizontal", "Vertical"])
                            if st.button("Apply Flip"):
                                if flip_type == "Horizontal":
                                    processed_image = image.transpose(Image.FLIP_LEFT_RIGHT)
                                else:
                                    processed_image = image.transpose(Image.FLIP_TOP_BOTTOM)
                    
                    # Display processed image
                    if processed_image != image:
                        st.subheader("✨ Processed Image")
                        st.image(processed_image, use_container_width=True)
                        
                        # Download processed image
                        buf = BytesIO()
                        processed_image.save(buf, format='PNG')
                        byte_im = buf.getvalue()
                        
                        st.download_button(
                            label="💾 Download Processed Image",
                            data=byte_im,
                            file_name="processed_image.png",
                            mime="image/png"
                        )
                            
                except Exception as e:
                    st.error(f"❌ Error processing image: {str(e)}")
            else:
                st.error("❌ PIL not available. Install with: `pip install Pillow`")
        else:
            st.info("👆 Upload an image to start processing")

    # Time Tools
    elif tool == "Time Tools":
        st.markdown("### ⏰ Time Tools")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🕐 Current Time")
            current_time = datetime.datetime.now()
            st.info(f"**Local Time:** {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
            st.info(f"**UTC Time:** {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Refresh button
            if st.button("🔄 Refresh Time"):
                st.rerun()
        
        with col2:
            st.subheader("⏱️ Stopwatch")
            
            if 'stopwatch_start' not in st.session_state:
                st.session_state.stopwatch_start = None
                st.session_state.stopwatch_running = False
            
            if st.button("▶️ Start Stopwatch"):
                st.session_state.stopwatch_start = datetime.datetime.now()
                st.session_state.stopwatch_running = True
            
            if st.button("⏹️ Stop Stopwatch") and st.session_state.stopwatch_running:
                elapsed = datetime.datetime.now() - st.session_state.stopwatch_start
                st.success(f"⏱️ Elapsed time: {elapsed}")
                st.session_state.stopwatch_running = False
            
            if st.session_state.stopwatch_running and st.session_state.stopwatch_start:
                elapsed = datetime.datetime.now() - st.session_state.stopwatch_start
                st.info(f"⏱️ Running: {elapsed}")
        
        # Timezone Converter
        st.subheader("🌍 Timezone Converter")
        
        if PYTZ_AVAILABLE:
            timezones = ['UTC', 'US/Eastern', 'US/Central', 'US/Mountain', 'US/Pacific', 
                        'Europe/London', 'Europe/Paris', 'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Kolkata']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                from_tz = st.selectbox("From Timezone", timezones, index=0)
            with col2:
                to_tz = st.selectbox("To Timezone", timezones, index=4)
            with col3:
                convert_time = st.time_input("Time to Convert", datetime.time(12, 0))
            
            if st.button("🔄 Convert Timezone"):
                try:
                    from_timezone = pytz.timezone(from_tz)
                    to_timezone = pytz.timezone(to_tz)
                    
                    # Create datetime object
                    dt = datetime.datetime.combine(datetime.date.today(), convert_time)
                    
                    # Localize and convert
                    localized_dt = from_timezone.localize(dt)
                    converted_dt = localized_dt.astimezone(to_timezone)
                    
                    st.success(f"✅ {from_tz}: {dt.strftime('%H:%M')} → {to_tz}: {converted_dt.strftime('%H:%M')}")
                    
                except Exception as e:
                    st.error(f"❌ Error converting timezone: {str(e)}")
        else:
            st.info("💡 Install pytz for timezone conversion: `pip install pytz`")

    # Text Tools
    elif tool == "Text Tools":
        st.markdown("### 📝 Text Tools")
        
        text_input = st.text_area("📝 Enter your text", height=150, placeholder="Type or paste your text here...")
        
        if text_input:
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📊 Text Statistics")
                
                chars = len(text_input)
                chars_no_spaces = len(text_input.replace(' ', ''))
                words = len(text_input.split())
                sentences = len([s for s in text_input.split('.') if s.strip()])
                paragraphs = len([p for p in text_input.split('\n\n') if p.strip()])
                
                st.metric("Characters", chars)
                st.metric("Characters (no spaces)", chars_no_spaces)
                st.metric("Words", words)
                st.metric("Sentences", sentences)
                st.metric("Paragraphs", paragraphs)
            
            with col2:
                st.subheader("🔧 Text Transformations")
                
                if st.button("🔤 UPPERCASE"):
                    st.code(text_input.upper())
                
                if st.button("🔡 lowercase"):
                    st.code(text_input.lower())
                
                if st.button("📐 Title Case"):
                    st.code(text_input.title())
                
                if st.button("🔄 Reverse"):
                    st.code(text_input[::-1])
                
                if st.button("🧹 Remove Extra Spaces"):
                    import re
                    cleaned = re.sub(r'\s+', ' ', text_input).strip()
                    st.code(cleaned)

    # File Manager
    elif tool == "File Manager":
        st.markdown("### 📁 File Manager")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📤 File Upload & Info")
            uploaded_files = st.file_uploader("Choose files", accept_multiple_files=True)
            
            if uploaded_files:
                for file in uploaded_files:
                    st.success(f"✅ {file.name}")
                    st.info(f"Size: {file.size} bytes")
                    st.info(f"Type: {file.type}")
                    
                    # Show file content for text files
                    if file.type == "text/plain":
                        content = str(file.read(), "utf-8")
                        with st.expander(f"📄 Content of {file.name}"):
                            st.text(content)
                        file.seek(0)  # Reset file pointer
        
        with col2:
            st.subheader("💾 Text File Generator")
            
            filename = st.text_input("📝 Filename", value="sample.txt")
            content = st.text_area("📄 Content", height=100, placeholder="Enter file content...")
            
            if content:
                # Create download button
                st.download_button(
                    label="💾 Download as Text File",
                    data=content,
                    file_name=filename,
                    mime="text/plain"
                )

    # Quick Tools Sidebar
    with st.sidebar:
        st.header("📊 System Status")
        
        # Dependency status
        dependencies = {
            "PyWhatKit": PWK_AVAILABLE,
            "Yagmail": YAGMAIL_AVAILABLE,
            "Geopy": GEOPY_AVAILABLE,
            "Folium": FOLIUM_AVAILABLE,
            "OpenCV": CV2_AVAILABLE,
            "Pillow": PIL_AVAILABLE,
            "Requests": REQUESTS_AVAILABLE,
            "PSUtil": PSUTIL_AVAILABLE,
            "PyTZ": PYTZ_AVAILABLE
        }
        
        for dep, available in dependencies.items():
            if available:
                st.success(f"✅ {dep}")
            else:
                st.error(f"❌ {dep}")
        
        st.markdown("---")
        
        # Quick system info
        st.subheader("⚡ Quick Tools")
        
        if st.button("💻 System Info", use_container_width=True):
            st.info(f"OS: {platform.system()}")
            st.info(f"Python: {platform.python_version()}")
            st.info(f"Processor: {platform.processor()}")
        
        if st.button("🌐 Network Check", use_container_width=True):
            if REQUESTS_AVAILABLE:
                try:
                    response = requests.get("https://httpbin.org/ip", timeout=5)
                    if response.status_code == 200:
                        st.success("✅ Internet connected")
                        data = response.json()
                        st.info(f"IP: {data.get('origin', 'Unknown')}")
                    else:
                        st.warning("⚠️ Connection issues")
                except:
                    st.error("❌ No internet connection")
            else:
                st.warning("⚠️ Requests module not available")
        
        if st.button("💾 Disk Space", use_container_width=True):
            try:
                total, used, free = shutil.disk_usage("/")
                st.info(f"Free: {free // (1024**3):.1f} GB")
                st.info(f"Total: {total // (1024**3):.1f} GB")
                st.info(f"Used: {(used/total)*100:.1f}%")
            except:
                st.warning("⚠️ Cannot access disk info")
        
        if st.button("🧠 Memory Info", use_container_width=True):
            if PSUTIL_AVAILABLE:
                try:
                    memory = psutil.virtual_memory()
                    st.info(f"Available: {memory.available // (1024**3):.1f} GB")
                    st.info(f"Total: {memory.total // (1024**3):.1f} GB")
                    st.info(f"Used: {memory.percent}%")
                except:
                    st.warning("⚠️ Cannot access memory info")
            else:
                st.warning("⚠️ PSUtil not available")
        
        st.markdown("---")
        st.markdown("### 💡 Installation Commands")
        st.code("""pip install streamlit pywhatkit yagmail geopy folium streamlit-folium opencv-python pillow requests psutil pytz""")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>💼 NeoToolkit - Professional Multi-Tool Application</p>
            <p>Built with Streamlit • Enhanced functionality & error handling</p>
        </div>
        """,
        unsafe_allow_html=True
    )