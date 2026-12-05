"""
Unified Streamlit Theme Configuration for LangChain Apps
Provides consistent dark theme styling across all Streamlit applications
"""

# Dark theme CSS
DARK_THEME_CSS = """
<style>
/* ==================== ROOT STYLING ==================== */
.stApp {
    background: linear-gradient(135deg, #0f1419 0%, #1a1f2e 100%);
    color: #e0e0e0;
}

/* ==================== HEADERS ==================== */
.header-container {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 12px;
    margin-bottom: 2rem;
    text-align: center;
    color: white;
    box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
}

.header-container h1 {
    margin: 0;
    font-size: 2.5rem;
    font-weight: bold;
    letter-spacing: -0.5px;
}

.header-container p {
    margin: 0.5rem 0 0 0;
    font-size: 1.1rem;
    opacity: 0.95;
    font-weight: 500;
}

.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    text-align: center;
    font-size: 2.5rem;
    font-weight: 800;
    padding: 2rem;
    margin-bottom: 1rem;
    border-radius: 12px;
    box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
    letter-spacing: -0.5px;
}

.sub-header {
    color: #b0b0b0;
    text-align: center;
    font-size: 1.1rem;
    margin-bottom: 2rem;
    font-weight: 500;
}

/* ==================== SIDEBAR ==================== */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1f2e 0%, #232b3c 100%);
    border-right: 1px solid #333d52;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #e0e0e0;
}

.sidebar-title {
    color: #667eea;
    font-weight: 700;
    font-size: 1.2rem;
    margin-bottom: 1.5rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* ==================== CARDS & CONTAINERS ==================== */
.input-section {
    background: linear-gradient(135deg, #1a1f2e 0%, #232b3c 100%);
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 2rem;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
    border: 1px solid #333d52;
}

.result-card {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    padding: 1.5rem;
    border-radius: 12px;
    margin: 1rem 0;
    border-left: 5px solid #667eea;
    box-shadow: 0 4px 16px rgba(102, 126, 234, 0.15);
    transition: all 0.3s ease;
    border: 1px solid #333d52;
}

.result-card:hover {
    box-shadow: 0 8px 24px rgba(102, 126, 234, 0.25);
    transform: translateY(-2px);
    border-color: #667eea;
}

.summary-box {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    padding: 1.5rem;
    border-radius: 12px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
    margin: 1rem 0;
    border: 1px solid #333d52;
    border-left: 5px solid #667eea;
}

.summary-section {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    padding: 1.5rem;
    border-radius: 12px;
    margin: 1.5rem 0;
    border-left: 5px solid #f093fb;
    box-shadow: 0 4px 16px rgba(240, 147, 251, 0.15);
    border: 1px solid #333d52;
}

.summary-title {
    color: #f093fb;
    font-weight: 700;
    font-size: 1.2rem;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 10px;
}

.summary-content {
    color: #d0d0d0;
    line-height: 1.7;
    font-size: 0.95rem;
}

.transcript-box {
    background: linear-gradient(135deg, #1a1f2e 0%, #232b3c 100%);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #667eea;
    margin: 1rem 0;
    max-height: 400px;
    overflow-y: auto;
    border: 1px solid #333d52;
    color: #d0d0d0;
}

.doc-content {
    background: linear-gradient(135deg, #1a1f2e 0%, #232b3c 100%);
    padding: 1.2rem;
    border-radius: 10px;
    border: 1px solid #333d52;
    margin: 1rem 0;
    max-height: 350px;
    overflow-y: auto;
    color: #d0d0d0;
    line-height: 1.6;
    font-size: 0.9rem;
}

/* ==================== LABELS & TEXT ==================== */
.info-label {
    font-weight: 700;
    color: #667eea;
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 0.5rem;
    display: inline-block;
}

.info-value {
    color: #d0d0d0;
    font-size: 1rem;
    font-weight: 500;
    margin-bottom: 0;
}

/* ==================== ALERT BOXES ==================== */
.success-message {
    background: linear-gradient(135deg, #1a4d2e 0%, #1f3a2d 100%);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #28a745;
    margin: 1rem 0;
    color: #90ee90;
    border: 1px solid #2d5a3d;
}

.error-message {
    background: linear-gradient(135deg, #4d1a1a 0%, #3a1f1f 100%);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #dc3545;
    margin: 1rem 0;
    color: #ff6b6b;
    border: 1px solid #5a2d2d;
}

.model-info {
    background: linear-gradient(135deg, #1a3a4d 0%, #1f3038 100%);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #17a2b8;
    margin: 1rem 0;
    color: #90d4f7;
    border: 1px solid #2d5a7a;
}

.warning-message {
    background: linear-gradient(135deg, #4d3a1a 0%, #3a3024 100%);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #ffc107;
    margin: 1rem 0;
    color: #ffd700;
    border: 1px solid #5a4a2d;
}

/* ==================== BUTTONS ==================== */
.stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 700;
    padding: 0.6rem 1.5rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-size: 0.9rem;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.stButton > button:active {
    transform: translateY(0);
    box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
}

/* ==================== INPUT FIELDS ==================== */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > select {
    background: linear-gradient(135deg, #1a1f2e 0%, #232b3c 100%);
    color: #e0e0e0;
    border: 1px solid #333d52;
    border-radius: 8px;
    padding: 0.6rem 0.8rem;
    font-size: 0.95rem;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus,
.stSelectbox > div > div > select:focus {
    border-color: #667eea;
    box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

/* ==================== EXPANDER ==================== */
.streamlit-expanderHeader {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    color: #667eea;
    border: 1px solid #333d52;
    border-radius: 8px;
}

.streamlit-expanderHeader:hover {
    background: linear-gradient(135deg, #2a3348 0%, #242e3d 100%);
}

/* ==================== TABS ==================== */
.stTabs [data-baseweb="tab-list"] {
    background-color: transparent;
    border-bottom: 2px solid #333d52;
}

.stTabs [data-baseweb="tab"] {
    color: #b0b0b0;
    border-bottom: 3px solid transparent;
}

.stTabs [data-baseweb="tab"][aria-selected="true"] {
    color: #667eea;
    border-bottom-color: #667eea;
}

/* ==================== RADIO & CHECKBOX ==================== */
.stRadio > label > div:first-child,
.stCheckbox > label > div:first-child {
    background-color: #232b3c;
    border-color: #333d52;
}

.stRadio > label > div:first-child[data-state="checked"],
.stCheckbox > label > div:first-child[data-state="checked"] {
    background-color: #667eea;
    border-color: #667eea;
}

/* ==================== SELECT BOX ==================== */
.stSelectbox {
    color: #e0e0e0;
}

/* ==================== METRIC ==================== */
.stMetric {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid #333d52;
}

/* ==================== COLUMNS ==================== */
.stColumn {
    color: #e0e0e0;
}

/* ==================== TEXT & CONTENT ==================== */
h1, h2, h3, h4, h5, h6 {
    color: #e0e0e0;
}

p, div, span {
    color: #d0d0d0;
}

a {
    color: #667eea;
    text-decoration: none;
}

a:hover {
    color: #764ba2;
    text-decoration: underline;
}

/* ==================== SCROLLBAR ==================== */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: #1a1f2e;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: #667eea;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #764ba2;
}

/* ==================== FOOTER ==================== */
footer {
    color: #808080;
    background: linear-gradient(180deg, transparent 0%, rgba(15, 20, 25, 0.8) 100%);
}

/* ==================== FOOTER TEXT ==================== */
footer > .content {
    color: #808080;
}

/* ==================== CUSTOM CLASSES FOR SPECIAL STYLING ==================== */
.highlight-box {
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
    border: 1px solid #667eea;
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
}

.feature-box {
    background: linear-gradient(135deg, #232b3c 0%, #1f2635 100%);
    border-left: 4px solid #667eea;
    padding: 1rem;
    border-radius: 8px;
    margin: 0.5rem 0;
    border: 1px solid #333d52;
}

.feature-box-title {
    color: #667eea;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

.feature-box-content {
    color: #d0d0d0;
    font-size: 0.9rem;
}

/* ==================== RESPONSIVE DESIGN ==================== */
@media (max-width: 768px) {
    .header-container h1 {
        font-size: 1.8rem;
    }

    .main-header {
        font-size: 1.8rem;
        padding: 1.5rem;
    }

    .stButton > button {
        padding: 0.5rem 1rem;
        font-size: 0.85rem;
    }
}
</style>
"""


def apply_theme():
    """
    Apply the dark theme to a Streamlit app.
    Call this function in your Streamlit app after st.set_page_config()
    
    Example:
        import streamlit as st
        from streamlit_theme import apply_theme
        
        st.set_page_config(page_title="My App", layout="wide")
        apply_theme()
    """
    import streamlit as st
    st.markdown(DARK_THEME_CSS, unsafe_allow_html=True)


# Color palette for reference
COLOR_PALETTE = {
    "primary": "#667eea",
    "secondary": "#764ba2",
    "success": "#28a745",
    "danger": "#dc3545",
    "warning": "#ffc107",
    "info": "#17a2b8",
    "dark_bg": "#0f1419",
    "dark_card": "#232b3c",
    "dark_border": "#333d52",
    "light_text": "#e0e0e0",
    "muted_text": "#b0b0b0",
    "accent_text": "#d0d0d0",
}
