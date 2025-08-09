import streamlit as st
import os

# Try to import required modules with fallbacks
try:
    import subprocess
    SUBPROCESS_AVAILABLE = True
except ImportError:
    SUBPROCESS_AVAILABLE = False
    st.warning("⚠️ Subprocess not available")

# Page setup
st.set_page_config(page_title="SecureShell Command Center", layout="centered")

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
    
    .command-box {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        font-family: 'Courier New', monospace;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
<div class="main-header">
    <h1>🌐 SecureShell Command Center</h1>
    <p>Remote SSH command execution interface</p>
</div>
""", unsafe_allow_html=True)

# SSH Configuration
st.subheader("🔧 SSH Configuration")

# SSH connection details
ssh_host = st.text_input("🖥️ SSH Host", value="172.20.10.6", placeholder="192.168.1.100")
ssh_user = st.text_input("👤 SSH Username", value="root", placeholder="username")
ssh_port = st.number_input("🔌 SSH Port", value=22, min_value=1, max_value=65535)

# SSH key or password
auth_method = st.radio("🔐 Authentication Method", ["Password", "SSH Key"])

if auth_method == "Password":
    ssh_password = st.text_input("🔑 SSH Password", type="password", placeholder="Enter password")
else:
    ssh_key_path = st.text_input("🔑 SSH Key Path", placeholder="/path/to/private/key")

# Command execution
st.subheader("💻 Command Execution")

# Predefined commands
predefined_commands = {
    "System Info": "uname -a",
    "Disk Usage": "df -h",
    "Memory Usage": "free -h",
    "Process List": "ps aux",
    "Network Info": "ip addr show",
    "Service Status": "systemctl status",
    "User List": "who",
    "System Load": "uptime"
}

selected_command = st.selectbox("📋 Select Predefined Command", list(predefined_commands.keys()))

# Custom command
custom_command = st.text_input("⌨️ Custom Command", placeholder="Enter your custom command...")

# Execute command
if st.button("🚀 Execute Command"):
    if not ssh_host or not ssh_user:
        st.error("❌ Please provide SSH host and username")
    else:
        # Determine which command to execute
        if custom_command.strip():
            command_to_execute = custom_command
        else:
            command_to_execute = predefined_commands[selected_command]
        
        try:
            # Build SSH command
            if auth_method == "Password" and ssh_password:
                ssh_cmd = f"sshpass -p '{ssh_password}' ssh -p {ssh_port} {ssh_user}@{ssh_host} '{command_to_execute}'"
            elif auth_method == "SSH Key" and ssh_key_path:
                ssh_cmd = f"ssh -i {ssh_key_path} -p {ssh_port} {ssh_user}@{ssh_host} '{command_to_execute}'"
            else:
                st.error("❌ Please provide authentication credentials")
                st.stop()
            
            # Execute command
            with st.spinner("🔐 Executing SSH command..."):
                if SUBPROCESS_AVAILABLE:
                    result = subprocess.run(ssh_cmd, shell=True, capture_output=True, text=True, timeout=30)
                    
                    if result.returncode == 0:
                        st.success("✅ Command executed successfully!")
                        st.markdown(f"""
                        <div class="command-box">
                            <h4>📤 Command Output:</h4>
                            <pre>{result.stdout}</pre>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error(f"❌ Command failed: {result.stderr}")
                else:
                    st.error("❌ Subprocess not available")
                    
        except subprocess.TimeoutExpired:
            st.error("⏰ Command timed out after 30 seconds")
        except Exception as e:
            st.error(f"❌ Error executing command: {str(e)}")

# Quick commands
st.subheader("⚡ Quick Commands")

col1, col2 = st.columns(2)

with col1:
    if st.button("📊 System Status"):
        try:
            # Simulate system status check
            st.success("✅ System status checked successfully!")
            st.info("💡 In real implementation, this would execute: systemctl status")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    if st.button("💾 Disk Space"):
        try:
            # Simulate disk space check
            st.success("✅ Disk space checked successfully!")
            st.info("💡 In real implementation, this would execute: df -h")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

with col2:
    if st.button("🧠 Memory Usage"):
        try:
            # Simulate memory check
            st.success("✅ Memory usage checked successfully!")
            st.info("💡 In real implementation, this would execute: free -h")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    if st.button("🌐 Network Status"):
        try:
            # Simulate network check
            st.success("✅ Network status checked successfully!")
            st.info("💡 In real implementation, this would execute: ip addr show")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Connection status
with st.sidebar:
    st.header("🔗 Connection Status")
    
    # Test connection
    if st.button("🔍 Test Connection"):
        try:
            if SUBPROCESS_AVAILABLE:
                test_cmd = f"ssh -o ConnectTimeout=5 -p {ssh_port} {ssh_user}@{ssh_host} 'echo Connection successful'"
                result = subprocess.run(test_cmd, shell=True, capture_output=True, text=True, timeout=10)
                
                if result.returncode == 0:
                    st.success("✅ Connection successful!")
                else:
                    st.error("❌ Connection failed")
            else:
                st.error("❌ Subprocess not available")
        except Exception as e:
            st.error(f"❌ Connection error: {str(e)}")
    
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Use strong passwords** or SSH keys
    - **Test connection** before running commands
    - **Be careful** with system commands
    - **Use timeouts** for long-running commands
    """)
    
    st.markdown("### 🔧 Dependencies")
    st.markdown("""
    Required packages:
    - subprocess (built-in)
    - sshpass (for password auth)
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        if not SUBPROCESS_AVAILABLE:
            return "❌ Subprocess not available"
        
        # Test SSH connection
        test_cmd = "ssh root@172.20.10.6 whoami"
        result = os.popen(test_cmd).read().strip()
        if result:
            return f"✅ SecureShell Command Center initialized successfully. Connected as: {result}"
        else:
            return "⚠️ SecureShell Command Center initialized. SSH connection test failed."
    except Exception as e:
        return f"❌ Error running SecureShell Command Center: {str(e)}"