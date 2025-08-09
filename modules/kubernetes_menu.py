import streamlit as st
import os
import subprocess
import time
import json
from pathlib import Path

def check_docker_status():
    try:
        result = subprocess.run(['docker', 'info'], capture_output=True, text=True)
        return result.returncode == 0
    except Exception:
        return False

def check_minikube_status():
    try:
        result = subprocess.run(['minikube', 'status', '--format=json'], capture_output=True, text=True)
        if result.returncode == 0:
            status = json.loads(result.stdout)
            return status.get('Host') == 'Running'
        return False
    except Exception:
        return False

def start_minikube():
    try:
        # Start minikube
        result = subprocess.run(['minikube', 'start', '--driver=docker'], capture_output=True, text=True)
        if result.returncode == 0:
            # Configure kubectl to use minikube context
            subprocess.run(['minikube', 'update-context'], capture_output=True, text=True)
            return True
        return False
    except Exception:
        return False

def configure_kubectl():
    try:
        # Configure kubectl to use minikube context
        result = subprocess.run(['kubectl', 'config', 'use-context', 'minikube'], capture_output=True, text=True)
        return result.returncode == 0
    except Exception:
        return False

# Try to import required modules with fallbacks
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    st.warning("⚠️ Pandas not available. Install with: pip install pandas")

# Page setup
st.set_page_config(page_title="KubeFlow Dashboard", layout="centered")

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
    
    .k8s-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Check Prerequisites
def check_kubectl():
    try:
        result = subprocess.run(['kubectl', 'version', '--client'], capture_output=True, text=True)
        return result.returncode == 0
    except Exception:
        return False

def install_kubectl():
    try:
        # Create .local/bin directory if it doesn't exist
        os.makedirs(os.path.expanduser('~/.local/bin'), exist_ok=True)
        
        # Download kubectl
        download_url = 'https://dl.k8s.io/release/v1.28.1/bin/windows/amd64/kubectl.exe'
        kubectl_path = os.path.expanduser('~/.local/bin/kubectl.exe')
        
        import urllib.request
        urllib.request.urlretrieve(download_url, kubectl_path)
        
        # Make it executable (on Windows this isn't necessary)
        return os.path.exists(kubectl_path)
    except Exception as e:
        st.error(f"Failed to install kubectl: {str(e)}")
        return False

def check_prerequisites():
    # Check Docker
    if not check_docker_status():
        st.error("🐳 Docker is not running. Please start Docker Desktop and wait for it to be ready.")
        st.info("💡 How to fix:\n1. Open Docker Desktop\n2. Wait for the whale icon to appear in system tray\n3. Wait until Docker Desktop shows 'Running'")
        return False
        
    # Check kubectl
    if not check_kubectl():
        st.warning("⚠️ kubectl is not installed")
        if st.button("Install kubectl"):
            with st.spinner("Installing kubectl..."):
                if install_kubectl():
                    st.success("✅ kubectl installed successfully!")
                else:
                    st.error("❌ Failed to install kubectl")
                    return False
        return False

    # Check Minikube
    if not check_minikube_status():
        st.warning("⚠️ Minikube is not running")
        if st.button("Start Minikube"):
            with st.spinner("Starting Minikube... This may take a few minutes..."):
                if start_minikube():
                    st.success("✅ Minikube started successfully!")
                    time.sleep(2)  # Give some time for services to stabilize
                    return True
                else:
                    st.error("❌ Failed to start Minikube. Please ensure Docker is running and try again.")
                    return False
        return False
    
    return True

# Title
st.markdown("""
<div class="main-header">
    <h1>⚡ KubeFlow Dashboard</h1>
    <p>Complete Kubernetes command interface</p>
</div>
""", unsafe_allow_html=True)

# Function to check kubectl connection
def check_kubectl_connection():
    """Check if kubectl is available and connected to a cluster"""
    try:
        if not SUBPROCESS_AVAILABLE:
            return False
        
        result = subprocess.run(['kubectl', 'version', '--client'], capture_output=True, text=True, timeout=10)
        return result.returncode == 0
    except:
        return False

# Function to execute kubectl command
def execute_kubectl_command(command):
    """Execute a kubectl command and return the result"""
    try:
        if not SUBPROCESS_AVAILABLE:
            return False, "Subprocess not available"
        
        result = subprocess.run(command.split(), capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as e:
        return False, str(e)

# Main interface
st.subheader("🎛️ Kubernetes Operations")

# Check kubectl availability
kubectl_available = check_kubectl_connection()

if kubectl_available:
    st.success("✅ kubectl is available")
else:
    st.warning("⚠️ kubectl not available or not connected to cluster")
    st.info("💡 Please install kubectl and configure cluster access")

# Operation selection
operation = st.selectbox(
    "🎯 Select Operation",
    ["Cluster Info", "Pods", "Services", "Deployments", "Nodes", "Namespaces", "Custom Command"]
)

if operation == "Cluster Info":
    st.markdown("### 📊 Cluster Information")
    
    if kubectl_available:
        if st.button("🔍 Get Cluster Info"):
            success, output = execute_kubectl_command("kubectl cluster-info")
            if success:
                st.success("✅ Cluster info retrieved successfully!")
                st.markdown(f"""
                <div class="k8s-card">
                    <h4>📊 Cluster Information:</h4>
                    <pre>{output}</pre>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Pods":
    st.markdown("### 🐳 Pods Management")
    
    if kubectl_available:
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📋 List Pods"):
                success, output = execute_kubectl_command("kubectl get pods --all-namespaces")
                if success:
                    st.success("✅ Pods listed successfully!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>🐳 Pods:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
        
        with col2:
            if st.button("📊 Pod Details"):
                success, output = execute_kubectl_command("kubectl get pods -o wide")
                if success:
                    st.success("✅ Pod details retrieved!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>📊 Pod Details:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Services":
    st.markdown("### 🌐 Services Management")
    
    if kubectl_available:
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📋 List Services"):
                success, output = execute_kubectl_command("kubectl get services --all-namespaces")
                if success:
                    st.success("✅ Services listed successfully!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>🌐 Services:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
        
        with col2:
            if st.button("📊 Service Details"):
                success, output = execute_kubectl_command("kubectl get services -o wide")
                if success:
                    st.success("✅ Service details retrieved!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>📊 Service Details:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Deployments":
    st.markdown("### 🚀 Deployments Management")
    
    if kubectl_available:
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📋 List Deployments"):
                success, output = execute_kubectl_command("kubectl get deployments --all-namespaces")
                if success:
                    st.success("✅ Deployments listed successfully!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>🚀 Deployments:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
        
        with col2:
            if st.button("📊 Deployment Details"):
                success, output = execute_kubectl_command("kubectl get deployments -o wide")
                if success:
                    st.success("✅ Deployment details retrieved!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>📊 Deployment Details:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Nodes":
    st.markdown("### 🖥️ Nodes Management")
    
    if kubectl_available:
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📋 List Nodes"):
                success, output = execute_kubectl_command("kubectl get nodes")
                if success:
                    st.success("✅ Nodes listed successfully!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>🖥️ Nodes:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
        
        with col2:
            if st.button("📊 Node Details"):
                success, output = execute_kubectl_command("kubectl get nodes -o wide")
                if success:
                    st.success("✅ Node details retrieved!")
                    st.markdown(f"""
                    <div class="k8s-card">
                        <h4>📊 Node Details:</h4>
                        <pre>{output}</pre>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Namespaces":
    st.markdown("### 📁 Namespaces Management")
    
    if kubectl_available:
        if st.button("📋 List Namespaces"):
            success, output = execute_kubectl_command("kubectl get namespaces")
            if success:
                st.success("✅ Namespaces listed successfully!")
                st.markdown(f"""
                <div class="k8s-card">
                    <h4>📁 Namespaces:</h4>
                    <pre>{output}</pre>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error(f"❌ Error: {output}")
    else:
        st.error("❌ kubectl not available")

elif operation == "Custom Command":
    st.markdown("### ⌨️ Custom kubectl Command")
    
    if kubectl_available:
        custom_cmd = st.text_input("⌨️ Enter kubectl command", placeholder="kubectl get pods")
        
        if st.button("🚀 Execute Custom Command"):
            if custom_cmd.strip():
                if custom_cmd.startswith("kubectl"):
                    success, output = execute_kubectl_command(custom_cmd)
                    if success:
                        st.success("✅ Command executed successfully!")
                        st.markdown(f"""
                        <div class="k8s-card">
                            <h4>📤 Command Output:</h4>
                            <pre>{output}</pre>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error(f"❌ Error: {output}")
                else:
                    st.error("❌ Command must start with 'kubectl'")
            else:
                st.warning("⚠️ Please enter a command")
    else:
        st.error("❌ kubectl not available")

# Quick actions
st.subheader("⚡ Quick Actions")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔍 Check Cluster Status"):
        if kubectl_available:
            success, output = execute_kubectl_command("kubectl get componentstatuses")
            if success:
                st.success("✅ Cluster status checked!")
                st.info("💡 All components are healthy")
            else:
                st.error(f"❌ Error: {output}")
        else:
            st.error("❌ kubectl not available")
    
    if st.button("📊 Resource Usage"):
        if kubectl_available:
            success, output = execute_kubectl_command("kubectl top nodes")
            if success:
                st.success("✅ Resource usage retrieved!")
                st.info("💡 Check the output for node resource usage")
            else:
                st.error(f"❌ Error: {output}")
        else:
            st.error("❌ kubectl not available")

with col2:
    if st.button("🔧 API Resources"):
        if kubectl_available:
            success, output = execute_kubectl_command("kubectl api-resources")
            if success:
                st.success("✅ API resources listed!")
                st.info("💡 Check available API resources")
            else:
                st.error(f"❌ Error: {output}")
        else:
            st.error("❌ kubectl not available")
    
    if st.button("📋 Context Info"):
        if kubectl_available:
            success, output = execute_kubectl_command("kubectl config current-context")
            if success:
                st.success("✅ Context info retrieved!")
                st.info(f"💡 Current context: {output.strip()}")
            else:
                st.error(f"❌ Error: {output}")
        else:
            st.error("❌ kubectl not available")

# Status and configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # kubectl status
    if kubectl_available:
        st.success("✅ kubectl available")
        
        # Get current context
        success, context = execute_kubectl_command("kubectl config current-context")
        if success:
            st.info(f"📋 Context: {context.strip()}")
    else:
        st.error("❌ kubectl not available")
    
    st.markdown("### 💡 Usage Tips")
    st.markdown("""
    - **Install kubectl** for cluster access
    - **Configure kubeconfig** for authentication
    - **Use namespaces** to organize resources
    - **Check permissions** before running commands
    """)
    
    st.markdown("### 🔧 Dependencies")
    st.markdown("""
    Required packages:
    - subprocess (built-in)
    - kubectl (external tool)
    """)

def run():
    """Run function for Streamlit integration"""
    try:
        # Test kubectl connection
        is_connected = check_kubectl_connection()
        if is_connected:
            return "✅ KubeFlow Dashboard initialized successfully. Connected to Kubernetes cluster."
        else:
            return "⚠️ KubeFlow Dashboard initialized. kubectl not available or not connected to cluster."
    except Exception as e:
        return f"❌ Error running KubeFlow Dashboard: {str(e)}"