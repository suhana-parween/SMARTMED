import streamlit as st

def inject_custom_css():
    """Injects custom CSS to style the Streamlit interface with a premium, clean healthcare look."""
    st.markdown("""
        <style>
        /* Import premium modern font */
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
        
        /* Apply font globally to all Streamlit elements */
        html, body, [class*="css"], [class*="st-"] {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
        }
        
        /* Hide default Streamlit badges, header and deploy button for bespoke branding */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display:none;}
        [data-testid="bundle-viewer-badge"] {display: none !important;}
        
        /* Modern light layout background */
        .stApp {
            background: linear-gradient(180deg, #F8FAFC 0%, #F1F5F9 50%, #EFF6FF 100%) !important;
        }
        
        /* Sidebar Styling overrides */
        [data-testid="stSidebar"] {
            background-color: #0F172A !important;
            box-shadow: 4px 0 15px 0 rgba(15, 23, 42, 0.05);
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #E2E8F0 !important;
            font-weight: 500;
        }
        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
            color: #CBD5E1 !important;
        }
        
        /* Input widget overrides */
        input[type="text"], input[type="number"], .stSelectbox > div {
            border-radius: 10px !important;
            border: 1px solid #CBD5E1 !important;
            transition: all 0.2s ease-in-out !important;
            background-color: white !important;
            box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05) !important;
        }
        
        input[type="text"]:focus, input[type="number"]:focus {
            border-color: #0D9488 !important;
            box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.15) !important;
        }
        
        /* Standard Streamlit Button Styling */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%) !important;
            color: white !important;
            border-radius: 10px !important;
            font-size: 15px !important;
            font-weight: 600 !important;
            padding: 0.6rem 1.8rem !important;
            border: none !important;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 6px -1px rgba(13, 148, 136, 0.15), 0 2px 4px -1px rgba(13, 148, 136, 0.08) !important;
        }
        
        div.stButton > button:first-child:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 15px -3px rgba(13, 148, 136, 0.25), 0 4px 6px -2px rgba(13, 148, 136, 0.1) !important;
            background: linear-gradient(135deg, #14b8a6 0%, #0d9488 100%) !important;
            color: white !important;
        }
        
        div.stButton > button:first-child:active {
            transform: translateY(0) !important;
        }
        
        /* Back button styling overrides to make it secondary in color */
        div.stButton > button[key*="back"] {
            background: #E2E8F0 !important;
            color: #334155 !important;
            box-shadow: none !important;
        }
        
        /* Card styling for forms */
        [data-testid="stForm"] {
            background-color: white !important;
            border-radius: 16px !important;
            padding: 35px !important;
            border: 1px solid #E2E8F0 !important;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.02), 0 8px 10px -6px rgba(0, 0, 0, 0.02) !important;
        }
        
        /* Custom disease cards styles */
        .disease-card {
            background: white;
            border-radius: 16px;
            padding: 26px 26px 20px 26px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.01), 0 2px 4px -1px rgba(0, 0, 0, 0.005);
            border-top: 4px solid #0EA5E9; /* Top accent color */
            border-left: 1px solid #E2E8F0;
            border-right: 1px solid #E2E8F0;
            border-bottom: 1px solid #E2E8F0;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            margin-bottom: -10px;
        }
        
        .disease-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.06), 0 10px 10px -5px rgba(0, 0, 0, 0.02);
            border-top-color: #0D9488;
        }
        
        .disease-card h3 {
            color: #1E3A8A;
            margin-top: 0;
            font-weight: 700;
            font-size: 20px;
        }
        
        .disease-card p {
            color: #475569;
            font-size: 14px;
            line-height: 1.6;
            margin-bottom: 0;
        }
        
        /* Result Callout Banners styling */
        .result-banner-high {
            background: linear-gradient(135deg, #FFF1F2 0%, #FFE4E6 100%) !important;
            border-left: 6px solid #F43F5E !important;
            color: #9F1239 !important;
            padding: 22px !important;
            border-radius: 12px !important;
            box-shadow: 0 4px 6px -1px rgba(244, 63, 94, 0.08) !important;
            margin-top: 20px;
            margin-bottom: 20px;
        }

        .result-banner-low {
            background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%) !important;
            border-left: 6px solid #10B981 !important;
            color: #065F46 !important;
            padding: 22px !important;
            border-radius: 12px !important;
            box-shadow: 0 4px 6px -1px rgba(16, 185, 129, 0.08) !important;
            margin-top: 20px;
            margin-bottom: 20px;
        }
        </style>
    """, unsafe_allow_html=True)

def render_header(title="SmartMed", subtitle="Unified Multi-Disease Risk Prediction Platform"):
    """Renders the main top header with custom medical icon styling."""
    st.markdown(f"""
        <div style="text-align: center; padding: 1.5rem 0 2.5rem 0;">
            <h1 style="color: #1E3A8A; font-weight: 700; font-size: 2.8rem; margin-bottom: 0.2rem;">
                🩺 {title}
            </h1>
            <p style="color: #0D9488; font-size: 1.2rem; font-weight: 400; margin-top: 0;">
                {subtitle}
            </p>
        </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Renders the copyright and diagnostic footer."""
    st.markdown("""
        <hr style="margin-top: 3rem; margin-bottom: 1.5rem; border-color: #E2E8F0;">
        <div style="text-align: center; color: #94A3B8; font-size: 0.85rem; padding-bottom: 2rem;">
            SmartMed Diagnostic Risk Assessment Platform © 2026. All Rights Reserved.<br>
            Designed for local screening and clinical educational training.
        </div>
    """, unsafe_allow_html=True)

def render_medical_disclaimer():
    """Renders the mandatory prominent medical disclaimer warning box."""
    st.warning("""
        ⚠️ **MANDATORY CLINICAL DISCLAIMER:** 
        This application uses machine learning algorithms to evaluate risk statistics based on self-reported clinical values. 
        It does **NOT** constitute medical advice, official diagnosis, clinical treatment, or a prescription. 
        All prediction results should only be utilized as an early pre-screening indicator. 
        Please consult a licensed doctor or qualified medical practitioner for formal diagnosis and diagnostic consultation.
    """)

def render_card_html(title: str, description: str, emoji: str = "📋"):
    """
    Helper to render the HTML structure of a disease card.
    The interactive Streamlit button should be placed immediately below this container.
    """
    return f"""
        <div class="disease-card">
            <h3>{emoji} {title}</h3>
            <p>{description}</p>
        </div>
    """
