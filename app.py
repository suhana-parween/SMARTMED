import streamlit as st
from datetime import datetime
import auth
import ml_logic
import reports
import os

# Configure Page Setup (Must be the very first Streamlit command)
st.set_page_config(
    page_title="SmartMed Platform",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 1. INITIALIZE DATABASE & TRAINING PIPELINE ---
auth.init_db()
ml_logic.init_models()

# --- 2. TRUE LIGHT THEME & DEEP ROYAL BLUE CUSTOM DESIGN SYSTEM CSS ---
st.markdown("""
<style>
/* Completely Hide default Streamlit Sidebar */
[data-testid="stSidebar"] {
    display: none !important;
}
section[data-testid="stSidebar"] {
    display: none !important;
}
div[data-testid="stSidebar"] {
    display: none !important;
}

/* Force App Canvas Background to White and Base Text to Dark Charcoal */
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stApp"] {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Force standard text wrappers and paragraphs to Dark Charcoal */
.stMarkdown, p, span, div, label, h1, h2, h3, h4, h5, h6 {
    color: #000000 !important;
}

/* Bold dark charcoal labels for all form inputs */
label p, label span {
    color: #000000 !important;
    font-weight: 700 !important;
}

/* Style input widgets: white background, dark text, clean slate border */
input[type="text"], input[type="number"], input[type="password"], select, textarea, div[data-baseweb="input"], div[data-baseweb="select"] {
    background-color: #ffffff !important;
    color: #000000 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
}

/* Target focused inputs for visibility */
input[type="text"]:focus, input[type="number"]:focus, input[type="password"]:focus {
    border-color: #0d6efd !important;
    box-shadow: 0 0 0 2px rgba(13, 110, 253, 0.2) !important;
}

/* Style options inside select box list popovers to be white with dark text */
div[data-baseweb="popover"], div[data-baseweb="menu"], ul[role="listbox"], li[role="option"] {
    background-color: #ffffff !important;
    color: #000000 !important;
}
div[role="option"] span, li[role="option"] div, ul[role="listbox"] div {
    color: #000000 !important;
    background-color: #ffffff !important;
}

/* Make the horizontal block of navigation behave like a floating pill */
div[data-testid="stHorizontalBlock"]:has(.nav-button-wrapper) {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 50px !important;
    padding: 10px 30px !important;
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.03), 0 4px 6px -2px rgba(0, 0, 0, 0.01) !important;
    margin-bottom: 30px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

/* Style the buttons inside the navbar */
div.nav-button-wrapper div.stButton > button {
    background: transparent !important;
    color: #475569 !important;
    border: none !important;
    font-weight: 600 !important;
    font-size: 16px !important;
    box-shadow: none !important;
    border-radius: 0px !important;
    padding: 8px 16px !important;
    border-bottom: 3px solid transparent !important;
}
div.nav-button-wrapper div.stButton > button:hover {
    color: #0d6efd !important;
    background: transparent !important;
}

/* Style active nav items with blue underline */
div.active-nav-tab div.stButton > button {
    color: #0d6efd !important;
    border-bottom: 3px solid #0d6efd !important;
    background: transparent !important;
}

/* Standard Streamlit Button Styling (Applies to cards, back buttons, login/signup forms, diagnostic forms) */
div.stButton > button:first-child {
    background: #0d6efd !important;
    color: #ffffff !important;
    border-radius: 8px !important;
    border: none !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.8rem !important;
    box-shadow: 0 4px 6px -1px rgba(13, 110, 253, 0.15) !important;
    transition: background-color 0.2s ease !important;
}
div.stButton > button:first-child:hover {
    background: #0a58ca !important;
    color: #ffffff !important;
}

/* Form Submit Button Styling */
div.stFormSubmitButton > button {
    background: #0d6efd !important;
    color: #ffffff !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.8rem !important;
    border: none !important;
    box-shadow: 0 4px 6px -1px rgba(13, 110, 253, 0.15) !important;
    width: 100% !important;
    transition: background-color 0.2s ease !important;
}
div.stFormSubmitButton > button:hover {
    background: #0a58ca !important;
    color: #ffffff !important;
}

/* Download Button Styling */
div.stDownloadButton > button {
    background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%) !important;
    color: #ffffff !important;
    border-radius: 10px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.8rem !important;
    border: none !important;
    box-shadow: 0 4px 6px -1px rgba(14, 165, 233, 0.15) !important;
    width: 100% !important;
}
div.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #38bdf8 0%, #0ea5e9 100%) !important;
    color: #ffffff !important;
}

/* Style form card container blocks */
div[data-testid="stForm"] {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 16px !important;
    padding: 30px !important;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05), 0 2px 4px -1px rgba(0,0,0,0.02) !important;
}

/* Style disease selection grid cards */
.disease-card {
    background-color: #ffffff !important;
    border: 2px solid #cbd5e1 !important;
    border-radius: 12px !important;
    padding: 24px !important;
    margin-bottom: 24px !important;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05) !important;
}
.card-title {
    font-size: 20px !important;
    font-weight: 800 !important;
    color: #1e3a8a !important;
    margin-bottom: 8px !important;
}
.card-desc {
    font-size: 14px !important;
    color: #334155 !important;
    margin-bottom: 16px !important;
}

/* Style benefit info cards */
.benefit-card {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
    padding: 16px !important;
    text-align: center !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05) !important;
}
</style>
""", unsafe_allow_html=True)

# GLOBAL DICTIONARIES
DISEASE_TITLE_MAP = {
    "heart": "Heart Attack Risk",
    "diabetes": "Diabetes Lifestyle Risk",
    "migraine": "Migraine Predictor",
    "kidney": "Kidney Stone Risk",
    "thyroid": "Thyroid Endocrine Risk"
}

# INITIALIZE STATE VARIABLES
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""
if 'auth_page' not in st.session_state:
    st.session_state.auth_page = "landing"
if 'active_tab' not in st.session_state:
    st.session_state.active_tab = "Home"
if 'selected_disease' not in st.session_state:
    st.session_state.selected_disease = ""
if 'show_results' not in st.session_state:
    st.session_state.show_results = False
if 'prediction' not in st.session_state:
    st.session_state.prediction = None
if 'form_id' not in st.session_state:
    st.session_state.form_id = 0
# === NEW: INPUT RESET MECHANISM START ===
if 'page' not in st.session_state:
    st.session_state.page = "Home_"
# === NEW: INPUT RESET MECHANISM END ===

# --- GATEWAY AUTHENTICATION FLOW 
if not st.session_state.logged_in:
    if st.session_state.auth_page == "landing":
        # Two-column split layout replicating Left Login, Right Doctor Illustration Design
        col_left, col_right = st.columns([1.1, 0.9])
        with col_left:
          #  st.title("SmartMed Platform Gateway  🩺")
            st.title("SmartMed Platform Gateway  ")
            st.write(
                "Welcome to **SmartMed: A Unified Multi-Disease Risk Prediction Platform**. "
                "Access clinical-grade risk assessments powered by machine learning algorithms using simple everyday inputs."
            )
            st.write("---")
            
            st.markdown("### Login to get started")
            if st.button("Login", use_container_width=True):
                st.session_state.auth_page = "login"
                st.rerun()
                
            st.write("")
            st.markdown("### Don't have an account?")
            if st.button("Sign Up", use_container_width=True):
                st.session_state.auth_page = "signup"
                st.rerun()
                
            st.write("")
            st.write("---")
            st.caption("© 2026 SmartMed. All rights reserved.")
            
        with col_right:
            try:
                st.image("login.png", use_container_width=True)
            except Exception:
                st.image("assets/login.png", use_container_width=True)

    elif st.session_state.auth_page == "login":
        col_left, col_right = st.columns([1.1, 0.9])
        with col_left:
            st.title("SmartMed Platform Gateway  ")
            with st.form("login_form"):
                st.subheader("Login to SmartMed")
                username = st.text_input("Username / Email", placeholder="Enter your username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submit = st.form_submit_button("Login to Get Started")
                
                if submit:
                    if auth.verify_user(username, password):
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.session_state.active_tab = "Home"
                        st.session_state.selected_disease = ""
                        st.success("Successfully logged in!")
                        st.rerun()
                    else:
                        st.error("Invalid credentials. Please try again.")
            if st.button("⬅️ Back"):
                st.session_state.auth_page = "landing"
                st.rerun()
        with col_right:
            try:
                st.image("login.png", use_container_width=True)
            except Exception:
                st.image("assets/login.png", use_container_width=True)

    elif st.session_state.auth_page == "signup":
        col_left, col_right = st.columns([1.1, 0.9])
        with col_left:
            st.title("SmartMed Platform Gateway 🩺")
            with st.form("signup_form"):
                st.subheader("Register Account")
                new_user = st.text_input("Choose Username", placeholder="Enter username")
                new_pass = st.text_input("Choose Password", type="password", placeholder="Enter password")
                conf_pass = st.text_input("Confirm Password", type="password", placeholder="Re-enter password")
                submit = st.form_submit_button("Sign Up")
                
                if submit:
                    if not new_user.strip() or not new_pass:
                        st.error("Fields cannot be empty.")
                    elif new_pass != conf_pass:
                        st.error("Passwords do not match.")
                    elif len(new_pass) < 6:
                        st.error("Password must be at least 6 characters.")
                    else:
                        if auth.create_user(new_user, new_pass):
                            st.success("Account created successfully! You may now login.")
                            st.session_state.auth_page = "login"
                            st.rerun()
                        else:
                            st.error("Username is already registered. Choose another one.")
            if st.button("⬅️ Back"):
                st.session_state.auth_page = "landing"
                st.rerun()
        with col_right:
            try:
                st.image("login.png", use_container_width=True)
            except Exception:
                st.image("assets/login.png", use_container_width=True)

# TRUE APP HOME PAGE (LOGGED IN) 
else:
    # === NEW: INPUT RESET MECHANISM START ===
    # Tracks the current target page as active_tab and selected_disease
    target_page = f"{st.session_state.active_tab}_{st.session_state.selected_disease}"
    if 'page' not in st.session_state:
        st.session_state.page = target_page

    # Execute custom state-clearing when target_page changes
    if st.session_state.page != target_page:
        # All disease-form keys to delete
        keys_to_clear = [
            "heart_age", "heart_sex", "heart_resting_bp", "heart_cholesterol", 
            "heart_fbs", "heart_max_hr", "heart_angina", "heart_cigarettes",
            "diabetes_age", "diabetes_weight", "diabetes_height", 
            "diabetes_bp_tier", "diabetes_hba1c", "diabetes_thirst", "diabetes_fam_hist",
            "migraine_frequency", "migraine_duration", "migraine_pain_char", 
            "migraine_visual_aura", "migraine_sensory", "migraine_sleep",
            "kidney_hydration", "kidney_sodium", "kidney_protein", 
            "kidney_caffeine", "kidney_uti", "kidney_genetic",
            "thyroid_sex", "thyroid_weight_flux", "thyroid_goiter", 
            "thyroid_fatigue", "thyroid_temp", "thyroid_tsh"
        ]
        for key in keys_to_clear:
            if key in st.session_state:
                del st.session_state[key]
        
        # Reset intermediate prediction flags
        st.session_state.prediction = None
        st.session_state.show_results = False
        
        # Update current page marker
        st.session_state.page = target_page
    # === NEW: INPUT RESET MECHANISM END ===

    # 1. HORIZONTAL TOP NAVIGATION NAVBAR (PILL NAVBAR)
    nav_cols = st.columns([2.5, 1, 1, 1, 1])
    with nav_cols[0]:
        st.markdown('<h3 style="color: #0d6efd; margin: 0; font-weight: 800; line-height: 40px;">🏥 SmartMed</h3>', unsafe_allow_html=True)
        
    with nav_cols[1]:
        active_class = "active-nav-tab" if st.session_state.active_tab == "Home" else ""
        st.markdown(f'<div class="nav-button-wrapper {active_class}">', unsafe_allow_html=True)
        if st.button("🏠 Home", key="nav_home", use_container_width=True):
            st.session_state.active_tab = "Home"
            st.session_state.selected_disease = ""
            st.session_state.show_results = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with nav_cols[2]:
        active_class = "active-nav-tab" if st.session_state.active_tab == "Dashboard" else ""
        st.markdown(f'<div class="nav-button-wrapper {active_class}">', unsafe_allow_html=True)
        if st.button("🎛️ Dashboard", key="nav_dash", use_container_width=True):
            st.session_state.active_tab = "Dashboard"
            st.session_state.selected_disease = ""
            st.session_state.show_results = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with nav_cols[3]:
        active_class = "active-nav-tab" if st.session_state.active_tab == "About" else ""
        st.markdown(f'<div class="nav-button-wrapper {active_class}">', unsafe_allow_html=True)
        if st.button("ℹ️ About", key="nav_about", use_container_width=True):
            st.session_state.active_tab = "About"
            st.session_state.selected_disease = ""
            st.session_state.show_results = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with nav_cols[4]:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("🚪 Logout", key="nav_logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.selected_disease = ""
            st.session_state.active_tab = "Home"
            st.session_state.auth_page = "landing"
            st.session_state.show_results = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
            
    st.write("---")

    # Active Tab Routing
    if st.session_state.active_tab == "Home":
        st.title("SmartMed Platform 🩺")
        st.write("")
        
        col_img, col_info = st.columns([1.1, 0.9])
        with col_img:
            try:
                st.image("image_f9b2ca.jpg", use_container_width=True)
            except Exception:
                st.image("assets/image_f9b2ca.jpg", use_container_width=True)
        with col_info:
            st.markdown(f"### **Welcome back, {st.session_state.username.title()}! 👋**")
            st.write(
                "SmartMed is a unified healthcare platform that uses advanced machine learning models "
                "to assess the risk of multiple diseases and help you take control of your health."
            )
            st.write(
                "Our platform evaluates risk statistics dynamically using Scikit-Learn Random Forest models, "
                "providing early warning diagnostic assessments."
            )
            st.info("💡 **Getting Started:** Select **🎛️ Dashboard** in the top navigation panel above to select a disease and start.")
            
        st.write("")
        st.markdown("### **Why Choose SmartMed?**")
        bcol1, bcol2, bcol3, bcol4 = st.columns(4)
        with bcol1:
            st.markdown("""
<div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; min-height: 250px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); display: flex; flex-direction: column; justify-content: flex-start; text-align: center;">
<div style="font-size: 24px; margin-bottom: 8px;">🛡️</div>
<h4 style="color: #0f172a; margin-top: 0; font-weight: 700;">Accurate Predictions</h4>
<p style="color: #475569; font-size: 14px; line-height: 1.5; margin: 0;">Powered by advanced machine learning algorithms.</p>
</div>
""", unsafe_allow_html=True)
        with bcol2:
            st.markdown("""
<div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; min-height: 250px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); display: flex; flex-direction: column; justify-content: flex-start; text-align: center;">
<div style="font-size: 24px; margin-bottom: 8px;">⚡</div>
<h4 style="color: #0f172a; margin-top: 0; font-weight: 700;">Instant Results</h4>
<p style="color: #475569; font-size: 14px; line-height: 1.5; margin: 0;">Get immediate risk assessment and health insights.</p>
</div>
""", unsafe_allow_html=True)
        with bcol3:
            st.markdown("""
<div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; min-height: 250px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); display: flex; flex-direction: column; justify-content: flex-start; text-align: center;">
<div style="font-size: 24px; margin-bottom: 8px;">📄</div>
<h4 style="color: #0f172a; margin-top: 0; font-weight: 700;">Detailed Reports</h4>
<p style="color: #475569; font-size: 14px; line-height: 1.5; margin: 0;">Download and share your health reports with ease.</p>
</div>
""", unsafe_allow_html=True)
        with bcol4:
            st.markdown("""
<div style="background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; min-height: 250px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); display: flex; flex-direction: column; justify-content: flex-start; text-align: center;">
<div style="font-size: 24px; margin-bottom: 8px;">🔒</div>
<h4 style="color: #0f172a; margin-top: 0; font-weight: 700;">Secure & Private</h4>
<p style="color: #475569; font-size: 14px; line-height: 1.5; margin: 0;">Your data is encrypted and completely confidential.</p>
</div>
""", unsafe_allow_html=True)
            
        st.write("")
        st.markdown("""
            <div style="background-color: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px; padding: 16px; text-align: center; margin-top: 20px;">
                💙 <strong>Early Detection, Better Prevention</strong><br>
                Take control of your health today. Predict risks before they become problems.
            </div>
        """, unsafe_allow_html=True)

    elif st.session_state.active_tab == "About":
        # Academic About Page Split Grid
        col_left, col_right = st.columns([3, 2])
        with col_left:
            st.markdown("## About SmartMed")
            st.markdown("<div style='border-top: 3px solid #0a58ca; width: 80px; margin-bottom: 20px;'></div>", unsafe_allow_html=True)
            
            st.write(
                "SmartMed is an intelligent, unified disease risk prediction platform built to replace complex clinical jargon "
                "with straightforward lifestyle analytics, encouraging proactive health awareness."
            )
            
            # Left-aligned HTML block to prevent Markdown from interpreting indentation as code blocks
            st.markdown("""
<div style="display: flex; gap: 15px; justify-content: space-between; margin-top: 25px;">
<div style="flex: 1; background-color: #ffffff; border: 1px solid #cbd5e1; border-radius: 12px; padding: 20px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.03);">
<div style="width: 50px; height: 50px; background-color: #eff6ff; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-bottom: 16px;">
<span style="font-size: 24px; color: #0a58ca;">🎯</span>
</div>
<h4 style="color: #0f172a; font-weight: 700; margin: 0 0 8px 0; font-size: 16px;">Our Mission</h4>
<div style="width: 30px; height: 3px; background-color: #0a58ca; margin-bottom: 16px; border-radius: 2px;"></div>
<p style="color: #475569; font-size: 13px; line-height: 1.5; margin: 0;">To bridge the gap between heavy clinical laboratory tests and everyday health tracking, making primary risk assessment accessible to everyone.</p>
</div>
<div style="flex: 1; background-color: #ffffff; border: 1px solid #cbd5e1; border-radius: 12px; padding: 20px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.03);">
<div style="width: 50px; height: 50px; background-color: #eff6ff; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-bottom: 16px;">
<span style="font-size: 20px; color: #0a58ca;">📞</span>
</div>
<h4 style="color: #0f172a; font-weight: 700; margin: 0 0 8px 0; font-size: 16px;">📞 Contact Us</h4>
<div style="width: 30px; height: 3px; background-color: #0a58ca; margin-bottom: 16px; border-radius: 2px;"></div>
<ul style="color: #0f172a; font-size: 13px; padding-left: 0; list-style-type: none; margin: 0; line-height: 1.8;">
<li><strong>📧 Email:</strong> smartmed@gmail.com</li>
<li><strong>📸 Instagram:</strong> @smartmed_health</li>
<li><strong>☎️ Phone Support:</strong> +1 (800) 555-0199</li>
</ul>
</div>
<div style="flex: 1; background-color: #ffffff; border: 1px solid #cbd5e1; border-radius: 12px; padding: 20px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.03);">
<div style="width: 50px; height: 50px; background-color: #eff6ff; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-bottom: 16px;">
<span style="font-size: 24px; color: #0a58ca;">🚀</span>
</div>
<h4 style="color: #0f172a; font-weight: 700; margin: 0 0 8px 0; font-size: 16px;">Future Scope</h4>
<div style="width: 30px; height: 3px; background-color: #0a58ca; margin-bottom: 16px; border-radius: 2px;"></div>
<ul style="color: #475569; font-size: 13px; padding-left: 0; list-style-type: none; margin: 0; line-height: 1.6;">
<li>✔️ OCR Medical Report Extraction</li>
<li>✔️ Automated Doctor Recommendation System</li>
<li>✔️ Cross-Platform Mobile Application</li>
</ul>
</div>
</div>
""", unsafe_allow_html=True)
            
        with col_right:
            try:
                st.image("assets/image_f99f89.png", use_container_width=True)
            except Exception:
                st.markdown("""
<div style="background-color: #f0f7ff; border-radius: 20px; padding: 40px; text-align: center; border: 2px dashed #bfdbfe; height: 380px; display: flex; flex-direction: column; justify-content: center; align-items: center; margin-top: 20px;">
<div style="font-size: 80px; margin-bottom: 20px;">🤖</div>
<h3 style="color: #0a58ca; font-weight: 700; margin: 0 0 10px 0; font-size: 20px;">🤖 SmartMed AI Assistant Active</h3>
<p style="color: #475569; font-size: 14px; line-height: 1.5; margin: 0 0 20px 0;">Our cloud engine is monitoring all 5 predictive disease modules in real-time to generate secure risk insights.</p>
<div style="background-color: #ffffff; border: 1px solid #0a58ca; border-radius: 8px; padding: 10px 20px; font-size: 14px; color: #0a58ca; font-weight: 600; display: inline-block;">
🩺 Active Diagnostic Pipeline
</div>
</div>
""", unsafe_allow_html=True)

    elif st.session_state.active_tab == "Dashboard":
        # Check if we should render results
        if st.session_state.show_results:
            pred_class, probability, input_dict, disease_name = st.session_state.prediction
            disease_title = DISEASE_TITLE_MAP.get(disease_name, disease_name.replace("_", " ").title())
            
            if st.button("⬅️ Back to Dashboard", key="btn_back_dashboard"):
                st.session_state.show_results = False
                st.session_state.selected_disease = ""
                st.session_state.prediction = None
                st.rerun()

            st.write("")
            now = datetime.now()
            date_str = now.strftime("%d %B %Y")
            time_str = now.strftime("%I:%M %p")
            
            if pred_class == 1:
                st.markdown(f"""
                    <div style="background-color: #fee2e2; border: 2px solid #ef4444; border-radius: 8px; padding: 16px; margin-bottom: 20px;">
                        <h4 style="color: #991b1b; margin: 0; font-weight: 800;">⚠️ High Risk Detected</h4>
                        <p style="color: #991b1b; margin: 4px 0 0 0;">The patient is predicted to have a high risk of <strong>{disease_title}</strong>.</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style="background-color: #d1fae5; border: 2px solid #10b981; border-radius: 8px; padding: 16px; margin-bottom: 20px;">
                        <h4 style="color: #065f46; margin: 0; font-weight: 800;">✅ No Significant Risk Detected</h4>
                        <p style="color: #065f46; margin: 4px 0 0 0;">The patient is predicted to have a low risk of <strong>{disease_title}</strong>.</p>
                    </div>
                """, unsafe_allow_html=True)

            # Metadata Info Block
            st.markdown(f"""
                <div style="background-color: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 20px;">
                    <strong>Patient:</strong> {st.session_state.username}<br>
                    <strong>Disease:</strong> {disease_title}<br>
                    <strong>Timestamp:</strong> {date_str} at {time_str}
                </div>
            """, unsafe_allow_html=True)
            
            # Bottom download and actions
            pdf_bytes = reports.generate_pdf_report(
                st.session_state.username,
                disease_name,
                input_dict,
                pred_class,
                probability,
                now.strftime("%Y-%m-%d %H:%M:%S")
            )
            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_bytes,
                file_name=f"SmartMed_{disease_title.replace(' ', '')}_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            
        elif st.session_state.selected_disease == "":
            st.subheader("Predictive Risk Dashboard")
            st.write("Select a disease category below to begin the assessment form:")
            st.write("")
            
            # Grid layout for 5 cards
            card_col1, card_col2, card_col3 = st.columns(3)
            with card_col1:
                st.markdown("""
                    <div class="disease-card">
                        <div class="card-title">❤️ Heart Attack Risk</div>
                        <div class="card-desc">Evaluate cardiovascular risk indicators, smoking habits, exercise, and stress levels.</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("Begin Heart Assessment", key="btn_card_heart", use_container_width=True):
                    st.session_state.form_id += 1
                    st.session_state.selected_disease = "heart"
                    st.rerun()
                    
                st.write("")
                st.markdown("""
                    <div class="disease-card">
                        <div class="card-title">💎 Kidney Stone Risk</div>
                        <div class="card-desc">Assess hydration levels, sodium/caffeine consumption, family history, and activity levels.</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("Begin Kidney Assessment", key="btn_card_kidney", use_container_width=True):
                    st.session_state.form_id += 1
                    st.session_state.selected_disease = "kidney"
                    st.rerun()

            with card_col2:
                st.markdown("""
                    <div class="disease-card">
                        <div class="card-title">🩸 Diabetes Lifestyle Risk</div>
                        <div class="card-desc">Analyze body mass index (BMI), high-sugar diets, and genetic family history.</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("Begin Diabetes Assessment", key="btn_card_diabetes", use_container_width=True):
                    st.session_state.form_id += 1
                    st.session_state.selected_disease = "diabetes"
                    st.rerun()
                    
                st.write("")
                st.markdown("""
                    <div class="disease-card">
                        <div class="card-title">🧬 Thyroid Endocrine Risk</div>
                        <div class="card-desc">Check exhaustion indicators, weight fluctuations, and temperature intolerances.</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("Begin Thyroid Assessment", key="btn_card_thyroid", use_container_width=True):
                    st.session_state.form_id += 1
                    st.session_state.selected_disease = "thyroid"
                    st.rerun()

            with card_col3:
                st.markdown("""
                    <div class="disease-card">
                        <div class="card-title">🤯 Migraine Predictor</div>
                        <div class="card-desc">Log screen exposure times, pain intensities, sleep logs, and nausea levels.</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("Begin Migraine Assessment", key="btn_card_migraine", use_container_width=True):
                    st.session_state.form_id += 1
                    st.session_state.selected_disease = "migraine"
                    st.rerun()

        else:
            disease = st.session_state.selected_disease
            disease_title = DISEASE_TITLE_MAP.get(disease, disease.replace("_", " ").title())
            
            if st.button("⬅️ Back to Grid List", key="btn_back_grid"):
                st.session_state.selected_disease = ""
                st.rerun()
                
            st.write("")
            st.subheader(f"{disease_title} Form")
            st.write("Please fill in the patient parameters below:")

            # === NEW: INPUT RESET MECHANISM START ===
            with st.form(f"risk_form_{st.session_state.form_id}"):
                # --- 1. HEART ATTACK RISK FORM ---
                if disease == "heart":
                    age = st.number_input("Age Profile (Years)", min_value=1, max_value=120, value=None, step=1, placeholder="Enter age...", key="heart_age")
                    sex_str = st.selectbox("Biological Sex", options=["Female", "Male"], index=None, placeholder="Select biological sex...", key="heart_sex")
                    resting_bp_str = st.selectbox("Resting Blood Pressure (mm Hg)", options=[
                        "Normal (<120)", 
                        "Elevated (120-129)", 
                        "Stage 1 Hypertension (130-139)", 
                        "Stage 2 Hypertension (>=140)"
                    ], index=None, placeholder="Select resting BP status...", key="heart_resting_bp")
                    cholesterol = st.number_input("Serum Cholesterol (mg/dl)", min_value=100, max_value=500, value=None, step=5, placeholder="Enter cholesterol...", key="heart_cholesterol")
                    fbs_str = st.selectbox("Fasting Blood Sugar", options=[
                        "Normal (<100 mg/dl)", 
                        "Prediabetic (100-125 mg/dl)", 
                        "Diabetic (>=126 mg/dl)"
                    ], index=None, placeholder="Select fasting blood sugar...", key="heart_fbs")
                    max_hr = st.number_input("Maximum Heart Rate Achieved (Thalach)", min_value=60, max_value=220, value=None, step=1, placeholder="Enter max heart rate...", key="heart_max_hr")
                    angina_str = st.selectbox("Exercise-Induced Angina (Chest Pain)", options=["No", "Yes"], index=None, placeholder="Select exercise-induced angina...", key="heart_angina")
                    cigarettes = st.number_input("Daily Cigarettes Smoked Count", min_value=0, max_value=100, value=None, step=1, placeholder="Enter daily cigarettes smoked count...", key="heart_cigarettes")
                    
                    submit_btn = st.form_submit_button("Submit Diagnostic Parameters")

                # --- 2. DIABETES LIFESTYLE RISK FORM ---
                elif disease == "diabetes":
                    age = st.number_input("Age Profile (Years)", min_value=1, max_value=120, value=None, step=1, placeholder="Enter age...", key="diabetes_age")
                    weight = st.number_input("Weight (kg)", min_value=10.0, max_value=250.0, value=None, step=0.5, placeholder="Enter weight in kg...", key="diabetes_weight")
                    height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=None, step=0.5, placeholder="Enter height in cm...", key="diabetes_height")
                    bp_tier_str = st.selectbox("Blood Pressure Tier", options=["Normal", "High"], index=None, placeholder="Select blood pressure tier...", key="diabetes_bp_tier")
                    hba1c_str = st.selectbox("HbA1c Level Equivalent", options=[
                        "Normal (<5.7%)", 
                        "Prediabetic (5.7-6.4%)", 
                        "Diabetic (>=6.5%)"
                    ], index=None, placeholder="Select HbA1c equivalent...", key="diabetes_hba1c")
                    thirst_str = st.selectbox("Polydipsia Symptoms (Frequent Thirst)", options=["No", "Yes"], index=None, placeholder="Select thirst symptoms...", key="diabetes_thirst")
                    fam_hist_str = st.selectbox("Family History Vector", options=["No", "Yes"], index=None, placeholder="Select family history...", key="diabetes_fam_hist")
                    
                    submit_btn = st.form_submit_button("Submit Diagnostic Parameters")

                # --- 3. MIGRAINE PREDICTOR FORM ---
                elif disease == "migraine":
                    frequency = st.number_input("Headache Frequency Per Month (Integer count)", min_value=0, max_value=31, value=None, step=1, placeholder="Enter frequency...", key="migraine_frequency")
                    duration = st.number_input("Pain Duration (Hours duration)", min_value=1.0, max_value=72.0, value=None, step=1.0, placeholder="Enter duration in hours...", key="migraine_duration")
                    pain_char_str = st.selectbox("Pain Character", options=["Throbbing/Pulsating", "Dull Ache", "Sharp/Stabbing"], index=None, placeholder="Select pain character...", key="migraine_pain_char")
                    visual_aura_str = st.selectbox("Visual Aura / Blur Sensitivity", options=["No", "Yes"], index=None, placeholder="Select visual aura...", key="migraine_visual_aura")
                    sensory_str = st.selectbox("Phonophobia/Photophobia (Light & Sound Aggravation)", options=["No", "Yes"], index=None, placeholder="Select sensory sensitivity...", key="migraine_sensory")
                    sleep_str = st.selectbox("Sleep Quality Disruptions", options=["Severe Insomnia", "Fragmented Rest", "Optimal Rest"], index=None, placeholder="Select sleep disruptions...", key="migraine_sleep")
                    
                    submit_btn = st.form_submit_button("Submit Diagnostic Parameters")

                # --- 4. KIDNEY STONE RISK FORM ---
                elif disease == "kidney":
                    hydration_str = st.selectbox("Daily Pure Hydration Fluid Volume", options=["Critically Low (<1L)", "Moderate (1-2L)", "Optimal (>2L)"], index=None, placeholder="Select hydration volume...", key="kidney_hydration")
                    sodium_str = st.selectbox("Dietary Sodium Load", options=["Low/Normal", "High Processed Salt Intake"], index=None, placeholder="Select sodium load...", key="kidney_sodium")
                    protein_str = st.selectbox("Animal Protein Consumption Frequency", options=["Daily", "2-3 Times a Week", "Rarely/Vegetarian"], index=None, placeholder="Select protein frequency...", key="kidney_protein")
                    caffeine = st.number_input("Daily Caffeine Intake (Cups per day)", min_value=0, max_value=20, value=None, step=1, placeholder="Enter cups per day...", key="kidney_caffeine")
                    uti_str = st.selectbox("History of Recurrent Urinary Tract Infections (UTIs)", options=["No", "Yes"], index=None, placeholder="Select UTI history...", key="kidney_uti")
                    genetic_str = st.selectbox("Genetic Lineage History", options=["No", "Yes"], index=None, placeholder="Select genetic lineage...", key="kidney_genetic")
                    
                    submit_btn = st.form_submit_button("Submit Diagnostic Parameters")

                # --- 5. THYROID RISK FORM ---
                elif disease == "thyroid":
                    sex_str = st.selectbox("Biological Sex", options=["Female", "Male"], index=None, placeholder="Select biological sex...", key="thyroid_sex")
                    weight_flux_str = st.selectbox("Unexplained Base Weight Flux", options=["Sudden Unprompted Weight Gain", "Sudden Unprompted Weight Loss", "Stable"], index=None, placeholder="Select weight flux...", key="thyroid_weight_flux")
                    goiter_str = st.selectbox("Thyroid Gland Palpation / Goiter Check", options=["No Swelling", "Visible/Felt Swelling"], index=None, placeholder="Select goiter check...", key="thyroid_goiter")
                    fatigue_str = st.selectbox("Fatigue Impact Scale", options=["Severe Lethargy", "Moderate Fatigue", "Normal Energy"], index=None, placeholder="Select fatigue impact...", key="thyroid_fatigue")
                    temp_str = st.selectbox("Ambient Temperature Intolerance", options=["Intolerant to Cold", "Intolerant to Heat", "Normal Tolerance"], index=None, placeholder="Select temperature intolerance...", key="thyroid_temp")
                    tsh_str = st.selectbox("Tsh Blood Screening Equivalent", options=["Normal Baselines", "Elevated Suspected Hypo", "Depressed Suspected Hyper"], index=None, placeholder="Select TSH blood screening...", key="thyroid_tsh")
                    
                    submit_btn = st.form_submit_button("Submit Diagnostic Parameters")

            # Process prediction after form submit
            if submit_btn:
                try:
                    with st.spinner("Analyzing parameters through RandomForest model..."):
                        pred_class, probability = ml_logic.predict_disease(disease)
                    
                    # Construct input_dict for result page and PDF report
                    if disease == "heart":
                        input_dict = {
                            "Age Profile": f"{st.session_state.heart_age} Years",
                            "Biological Sex": st.session_state.heart_sex,
                            "Resting Blood Pressure": st.session_state.heart_resting_bp,
                            "Serum Cholesterol": f"{st.session_state.heart_cholesterol} mg/dl",
                            "Fasting Blood Sugar": st.session_state.heart_fbs,
                            "Maximum Heart Rate Achieved (Thalach)": f"{st.session_state.heart_max_hr} bpm",
                            "Exercise-Induced Angina": st.session_state.heart_angina,
                            "Daily Cigarettes Smoked Count": st.session_state.heart_cigarettes
                        }
                    elif disease == "diabetes":
                        weight = float(st.session_state.diabetes_weight)
                        height = float(st.session_state.diabetes_height)
                        bmi = weight / ((height / 100.0) ** 2)
                        input_dict = {
                            "Age Profile": f"{st.session_state.diabetes_age} Years",
                            "Weight": f"{weight} kg",
                            "Height": f"{height} cm",
                            "Calculated BMI": f"{bmi:.2f}",
                            "Blood Pressure Tier": st.session_state.diabetes_bp_tier,
                            "HbA1c Level Equivalent": st.session_state.diabetes_hba1c,
                            "Polydipsia Symptoms (Frequent Thirst)": st.session_state.diabetes_thirst,
                            "Family History Vector": st.session_state.diabetes_fam_hist
                        }
                    elif disease == "migraine":
                        input_dict = {
                            "Headache Frequency Per Month": f"{st.session_state.migraine_frequency} times/month",
                            "Pain Duration": f"{st.session_state.migraine_duration} Hours",
                            "Pain Character": st.session_state.migraine_pain_char,
                            "Visual Aura / Blur Sensitivity": st.session_state.migraine_visual_aura,
                            "Phonophobia/Photophobia": st.session_state.migraine_sensory,
                            "Sleep Quality Disruptions": st.session_state.migraine_sleep
                        }
                    elif disease == "kidney":
                        input_dict = {
                            "Daily Pure Hydration Fluid Volume": st.session_state.kidney_hydration,
                            "Dietary Sodium Load": st.session_state.kidney_sodium,
                            "Animal Protein Frequency": st.session_state.kidney_protein,
                            "Daily Caffeine Intake": f"{st.session_state.kidney_caffeine} cups/day",
                            "History of Recurrent UTIs": st.session_state.kidney_uti,
                            "Genetic Lineage History": st.session_state.kidney_genetic
                        }
                    elif disease == "thyroid":
                        input_dict = {
                            "Biological Sex": st.session_state.thyroid_sex,
                            "Unexplained Base Weight Flux": st.session_state.thyroid_weight_flux,
                            "Thyroid Gland Palpation / Goiter Check": st.session_state.thyroid_goiter,
                            "Fatigue Impact Scale": st.session_state.thyroid_fatigue,
                            "Ambient Temperature Intolerance": st.session_state.thyroid_temp,
                            "Tsh Blood Screening Equivalent": st.session_state.thyroid_tsh
                        }

                    st.session_state.prediction = (pred_class, probability, input_dict, disease)
                    st.session_state.show_results = True
                    st.rerun()
                except ValueError as e:
                    st.error(f"⚠️ {str(e)}")
            # === NEW: INPUT RESET MECHANISM END ===
