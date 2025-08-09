import streamlit as st
import importlib.util
import sys
import os
import json
import logging
from pathlib import Path
from typing import Dict, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum
import traceback

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Professional Toolkit Suite",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

class ModuleStatus(Enum):
    SUCCESS = "success"
    WARNING = "warning" 
    ERROR = "error"
    NOT_FOUND = "not_found"

@dataclass
class ModuleInfo:
    name: str
    file: str
    description: str
    features: list
    dependencies: list
    category: str
    version: str = "1.0.0"
    
class ToolkitManager:
    """Main class to manage the toolkit suite"""
    
    def __init__(self):
        self.modules_dir = Path("modules")
        self.config_file = Path("config.json")
        self.modules = self._load_module_config()
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Ensure required directories exist"""
        self.modules_dir.mkdir(exist_ok=True)
        (self.modules_dir / "__init__.py").touch(exist_ok=True)
    
    def _load_module_config(self) -> Dict[str, ModuleInfo]:
        """Load module configuration"""
        default_modules = {
            "🌐 SecureShell Command Center": ModuleInfo(
                name="SecureShell Command Center",
                file="Linux_Streamlit.py",  # <-- Corrected
                description="Remote SSH command execution interface with secure authentication",
                features=["SSH Connection Management", "Remote Command Execution", "System Monitoring", "Security Features"],
                dependencies=["paramiko", "cryptography"],
                category="System Administration"
            ),
            "📊 IntelliTrader Pro": ModuleInfo(
                name="IntelliTrader Pro", 
                file="multitoolchain.py",  # <-- Corrected
                description="Advanced business intelligence & market analysis platform",
                features=["Stock Market Analysis", "AI-Powered Insights", "Market News", "Business Intelligence"],
                dependencies=["yfinance", "pandas", "numpy", "plotly"],
                category="Finance & Analytics"
            ),
            "💼 NeoToolkit": ModuleInfo(
                name="NeoToolkit",
                file="Pythonmenu.py",  # <-- Corrected
                description="Smart professional toolkit with multiple communication tools",
                features=["Email Automation", "Communication Tools", "Utility Functions"],
                dependencies=["smtplib", "email"],
                category="Utilities"
            ),
            "🤖 ML Projects Hub": ModuleInfo(
                name="ML Projects Hub",
                file="ml_projects.py",
                description="Machine Learning Projects Collection",
                features=["Titanic Survival Prediction", "Solitaire Game Analysis"],
                dependencies=["scikit-learn", "pandas", "seaborn", "matplotlib"],
                category="Machine Learning"
            ),
            "💎 Diamond Price Predictor": ModuleInfo(
                name="Diamond Price Predictor",
                file="solitairepredict.py",  # <-- Corrected
                description="ML-powered diamond price estimation using Linear Regression",
                features=["Price Prediction", "Market Analysis", "Quality Assessment", "Investment Insights"],
                dependencies=["scikit-learn", "pandas", "numpy", "seaborn"],
                category="Machine Learning"
            ),
            "🐳 Docker Manager": ModuleInfo(
                name="Docker Manager",
                file="docker_streamlit.py",  # <-- Corrected
                description="Complete Docker container management interface", 
                features=["Container Management", "Image Operations", "Network Control", "Volume Management"],
                dependencies=["docker", "psutil"],
                category="DevOps"
            ),
            "🛠️ Multi-Function Platform": ModuleInfo(
                name="Multi-Function Platform",
                file="Docker_tasksmenu.py",  # <-- Corrected
                description="Integrated platform with email, WhatsApp, ML, and Docker features",
                features=["Email Automation", "WhatsApp Integration", "ML Predictions", "Docker Operations"],
                dependencies=["docker", "pywhatkit", "scikit-learn", "smtplib"],
                category="Integration"
            ),
            "👋 Gesture Control System": ModuleInfo(
                name="Gesture Control System",
                file="Gesture_project.py",  # <-- Corrected
                description="Advanced hand gesture recognition with social media integration",
                features=["Hand Tracking", "Gesture Recognition", "Social Media Integration", "Real-time Processing"],
                dependencies=["opencv-python", "mediapipe", "numpy"],
                category="Computer Vision"
            ),
            "⚡ KubeFlow Dashboard": ModuleInfo(
                name="KubeFlow Dashboard",
                file="kubernetes_menu.py",  # <-- Corrected
                description="Complete Kubernetes cluster management interface",
                features=["Cluster Management", "Pod Operations", "Service Control", "Resource Monitoring"],
                dependencies=["kubernetes", "pyyaml"],
                category="DevOps"
            ),
            "🔒 PropGuard AI": ModuleInfo(
                name="PropGuard AI",
                file="langproject.py",  # <-- Corrected
                description="AI-powered property listing scam detection using LangChain",
                features=["Scam Detection", "Rent Validation", "Location Verification", "Expert Q&A"],
                dependencies=["langchain", "openai", "transformers"],
                category="AI Security"
            )
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    config_data = json.load(f)
                    # Convert dict to ModuleInfo objects
                    modules = {}
                    for key, data in config_data.items():
                        modules[key] = ModuleInfo(**data)
                    return modules
            except Exception as e:
                logger.warning(f"Failed to load config: {e}. Using defaults.")
                
        return default_modules
    
    def save_config(self):
        """Save current module configuration"""
        try:
            config_data = {}
            for key, module_info in self.modules.items():
                config_data[key] = {
                    'name': module_info.name,
                    'file': module_info.file,
                    'description': module_info.description,
                    'features': module_info.features,
                    'dependencies': module_info.dependencies,
                    'category': module_info.category,
                    'version': module_info.version
                }
            
            with open(self.config_file, 'w') as f:
                json.dump(config_data, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save config: {e}")
    
    def get_module_status(self, module_info: ModuleInfo) -> Tuple[ModuleStatus, str]:
        """Get the status of a module"""
        module_path = self.modules_dir / module_info.file
        
        if not module_path.exists():
            return ModuleStatus.NOT_FOUND, f"Module file '{module_info.file}' not found"
        
        try:
            # Check if module can be imported
            spec = importlib.util.spec_from_file_location("temp_module", module_path)
            if spec is None:
                return ModuleStatus.ERROR, "Invalid module specification"
            
            module = importlib.util.module_from_spec(spec)
            
            # Basic syntax check
            with open(module_path, 'r', encoding='utf-8') as f:
                source_code = f.read()
                compile(source_code, str(module_path), 'exec')
            
            return ModuleStatus.SUCCESS, "Module ready"
            
        except SyntaxError as e:
            return ModuleStatus.ERROR, f"Syntax error: {str(e)}"
        except ImportError as e:
            return ModuleStatus.WARNING, f"Import issues: {str(e)}"
        except Exception as e:
            return ModuleStatus.ERROR, f"Error: {str(e)}"
    
    def load_and_run_module(self, module_info: ModuleInfo) -> Optional[Any]:
        """Load and run a specific module"""
        module_path = self.modules_dir / module_info.file
        
        if not module_path.exists():
            st.error(f"❌ Module file not found: {module_path}")
            self._show_module_template(module_info)
            return None
        
        try:
            # Clear any existing module from sys.modules
            module_name = f"toolkit_module_{module_info.file.replace('.py', '')}"
            if module_name in sys.modules:
                del sys.modules[module_name]
            
            spec = importlib.util.spec_from_file_location(module_name, module_path)
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            
            # Execute the module
            spec.loader.exec_module(module)
            
            # Try to run the module's main function
            if hasattr(module, 'main'):
                module.main()
            elif hasattr(module, 'run'):
                module.run()
            elif hasattr(module, 'app'):
                module.app()
            else:
                st.warning("⚠️ Module loaded but no main/run/app function found")
                st.info("The module has been executed. Check above for any output.")
            
            return module
            
        except Exception as e:
            logger.error(f"Error running module {module_info.name}: {traceback.format_exc()}")
            st.error(f"❌ Error running {module_info.name}: {str(e)}")
            self._show_error_help(module_info, str(e))
            return None
    
    def _show_module_template(self, module_info: ModuleInfo):
        """Show a template for creating the missing module"""
        st.info(f"📝 Create a new module file: `modules/{module_info.file}`")
        
        template = f'''import streamlit as st

def main():
    """
    {module_info.description}
    
    Features:
    {chr(10).join(f"    - {feature}" for feature in module_info.features)}
    """
    st.title("{module_info.name}")
    st.markdown("{module_info.description}")
    
    # Add your module implementation here
    st.info("🚧 Module implementation needed")
    
    # Example sections
    with st.expander("Features"):
        for feature in {module_info.features}:
            st.markdown(f"- {{feature}}")
    
    with st.expander("Dependencies"):
        st.code("""
        # Install required packages:
        pip install {' '.join(module_info.dependencies)}
        """)

if __name__ == "__main__":
    main()
'''
        
        with st.expander("📋 Module Template"):
            st.code(template, language="python")
    
    def _show_error_help(self, module_info: ModuleInfo, error: str):
        """Show helpful error information"""
        st.markdown("### 🔧 Troubleshooting")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Common Solutions:**")
            st.markdown("""
            - Install missing dependencies
            - Check Python syntax
            - Verify file permissions
            - Check import paths
            """)
        
        with col2:
            st.markdown("**Dependencies:**")
            for dep in module_info.dependencies:
                st.code(f"pip install {dep}")
        
        with st.expander("🐛 Error Details"):
            st.code(error)

class StyleManager:
    """Manage application styling"""
    
    @staticmethod
    def apply_custom_css():
        """Apply custom CSS styling"""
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
            
            .module-card {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 12px;
                padding: 1.5rem;
                margin: 1rem 0;
                transition: all 0.3s ease;
            }
            
            .module-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
                border-color: rgba(102, 126, 234, 0.3);
            }
            
            .status-indicator {
                display: inline-block;
                width: 10px;
                height: 10px;
                border-radius: 50%;
                margin-right: 8px;
            }
            
            .status-success { background-color: #4CAF50; }
            .status-warning { background-color: #FF9800; }
            .status-error { background-color: #f44336; }
            .status-not_found { background-color: #9E9E9E; }
            
            .category-badge {
                display: inline-block;
                background: rgba(102, 126, 234, 0.2);
                color: #667eea;
                padding: 0.25rem 0.75rem;
                border-radius: 15px;
                font-size: 0.8rem;
                margin: 0.25rem 0;
            }
            
            .metric-container {
                text-align: center;
                padding: 1rem;
                background: rgba(255, 255, 255, 0.05);
                border-radius: 8px;
                margin: 0.5rem 0;
            }
        </style>
        """, unsafe_allow_html=True)

def main():
    """Main application function"""
    
    # Initialize managers
    toolkit = ToolkitManager()
    style_manager = StyleManager()
    
    # Apply styling
    style_manager.apply_custom_css()
    
    # Main header
    st.markdown("""
    <div class="main-header">
        <h1>🚀 Professional Toolkit Suite</h1>
        <p>Comprehensive collection of professional tools and applications</p>
        <p><strong>9 Integrated Modules</strong> • <strong>Advanced Features</strong> • <strong>Professional Grade</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🎯 Module Selection")
        
        # Category filter
        categories = list(set(module.category for module in toolkit.modules.values()))
        selected_category = st.selectbox(
            "Filter by category:",
            ["All"] + sorted(categories)
        )
        
        # Filter modules by category
        filtered_modules = toolkit.modules
        if selected_category != "All":
            filtered_modules = {
                k: v for k, v in toolkit.modules.items() 
                if v.category == selected_category
            }
        
        # Module selection
        if filtered_modules:
            selected_module_key = st.selectbox(
                "Choose a module:",
                list(filtered_modules.keys()),
                index=0
            )
            selected_module = filtered_modules[selected_module_key]
        else:
            st.warning("No modules found in selected category")
            selected_module_key = None
            selected_module = None
        
        st.markdown("---")
        
        # System status overview
        st.markdown("### 📊 System Status")
        
        status_counts = {status: 0 for status in ModuleStatus}
        
        for module_info in toolkit.modules.values():
            status, _ = toolkit.get_module_status(module_info)
            status_counts[status] += 1
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f'<div class="metric-container">✅ Ready<br><strong>{status_counts[ModuleStatus.SUCCESS]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-container">⚠️ Warning<br><strong>{status_counts[ModuleStatus.WARNING]}</strong></div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown(f'<div class="metric-container">❌ Error<br><strong>{status_counts[ModuleStatus.ERROR]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-container">📂 Missing<br><strong>{status_counts[ModuleStatus.NOT_FOUND]}</strong></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Module details
        if selected_module:
            st.markdown(f"### 📋 Module Info")
            st.markdown(f'<div class="category-badge">{selected_module.category}</div>', unsafe_allow_html=True)
            st.markdown(f"**Version:** {selected_module.version}")
            
            status, status_msg = toolkit.get_module_status(selected_module)
            status_class = f"status-{status.value}"
            st.markdown(f"""
            <div style="margin: 1rem 0;">
                <span class="status-indicator {status_class}"></span>
                <strong>Status:</strong> {status_msg}
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander("📝 Description"):
                st.markdown(selected_module.description)
            
            with st.expander("⚡ Features"):
                for feature in selected_module.features:
                    st.markdown(f"• {feature}")
            
            with st.expander("📦 Dependencies"):
                for dep in selected_module.dependencies:
                    st.code(f"pip install {dep}")
    
    # Main content area
    if selected_module:
        # Module header
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"## {selected_module_key}")
            st.markdown(f"*{selected_module.description}*")
        with col2:
            if st.button("🔄 Reload Module", help="Reload the current module"):
                st.rerun()
        
        # Module execution
        st.markdown("---")
        
        with st.container():
            try:
                module = toolkit.load_and_run_module(selected_module)
                if module:
                    st.success(f"✅ {selected_module.name} executed successfully!")
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
                logger.error(f"Unexpected error in main: {traceback.format_exc()}")
    
    else:
        st.markdown("## 👈 Select a module from the sidebar to get started")
        
        # Show all modules overview
        st.markdown("### 📚 Available Modules")
        
        # Group by category
        categories = {}
        for key, module in toolkit.modules.items():
            if module.category not in categories:
                categories[module.category] = []
            categories[module.category].append((key, module))
        
        for category, modules in categories.items():
            st.markdown(f"#### {category}")
            
            for key, module in modules:
                status, status_msg = toolkit.get_module_status(module)
                status_icon = {
                    ModuleStatus.SUCCESS: "✅",
                    ModuleStatus.WARNING: "⚠️", 
                    ModuleStatus.ERROR: "❌",
                    ModuleStatus.NOT_FOUND: "📂"
                }[status]
                
                st.markdown(f"""
                <div class="module-card">
                    <h5>{key} {status_icon}</h5>
                    <p>{module.description}</p>
                    <div class="category-badge">{module.category}</div>
                </div>
                """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 📊 Statistics")
        st.markdown(f"**Total Modules:** {len(toolkit.modules)}")
        st.markdown(f"**Categories:** {len(set(m.category for m in toolkit.modules.values()))}")
    
    with col2:
        st.markdown("### 🏗️ Architecture")
        st.markdown("""
        - **Modular Design**
        - **Dynamic Loading** 
        - **Error Handling**
        - **Status Monitoring**
        """)
    
    with col3:
        st.markdown("### 💡 Quick Tips")
        st.markdown("""
        - Use category filters
        - Check module status
        - Install dependencies
        - Reload when needed
        """)

if __name__ == "__main__":
    main()