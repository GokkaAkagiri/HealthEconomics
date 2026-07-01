import streamlit as st
import src.ui_texts as texts

st.set_page_config(
    page_title="Methodology - 分析手法と理論背景",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Noto+Sans+JP:wght@300;400;500;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', 'Noto Sans JP', sans-serif; }
    .stApp { background-color: #f8fafc; color: #1e293b; }
    
    /* メインコンテンツ（サイドバー以外）のテキストカラーをネイビーに強制 */
    .main .stMarkdown p, .main .stMarkdown span, .main .stMarkdown li, 
    .main h1, .main h2, .main h3, .main h4, .main h5, .main h6, .main label,
    button[data-baseweb="tab"] p, button[data-baseweb="tab"] span { 
        color: #1e293b !important; 
    }
    div[data-testid="stAlert"] * { color: inherit !important; }
    
    /* サイドバーをダークテーマ化 */
    [data-testid="stSidebar"] { 
        background: #0f172a !important; 
        border-right: 1px solid #1e293b; 
    }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label, [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #f8fafc !important;
    }
    
    h1, h2, h3 { color: #0f172a; font-weight: 700; }
    h1 { border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; margin-bottom: 30px; }
    h2 { margin-top: 40px; color: #3b82f6; }
    
    .content-box {
        background: #ffffff;
        border-radius: 12px;
        padding: 30px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        margin-bottom: 20px;
        line-height: 1.8;
    }
    
    .formula {
        background: #f1f5f9;
        padding: 15px;
        border-radius: 8px;
        font-family: monospace;
        color: #0284c7;
        text-align: center;
        font-size: 1.1rem;
        margin: 20px 0;
        border: 1px solid #cbd5e1;
    }
    
    .highlight { color: #db2777; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.title(texts.METHODOLOGY_TITLE)

st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_INTRO}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC1_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC1_TEXT}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC2_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC2_TEXT}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC3_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC3_TEXT}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC4_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC4_TEXT}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC5_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC5_TEXT}
</div>
""", unsafe_allow_html=True)

st.markdown(texts.METHODOLOGY_SEC6_TITLE)
st.markdown(f"""
<div class="content-box">
{texts.METHODOLOGY_SEC6_TEXT}
</div>
""", unsafe_allow_html=True)
