import streamlit as st
import src.ui_texts as texts

st.set_page_config(
    page_title="地域医療インフラ・ダッシュボード トップ",
    page_icon="🏥",
    layout="wide"
)

# === プレミアムCSS ===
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
    
    h1 {
        background: linear-gradient(135deg, #0f172a 0%, #3b82f6 50%, #0ea5e9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        margin-bottom: 0.2em;
        text-align: center;
        font-size: 3.5rem !important;
        letter-spacing: -1px;
    }
    .hero-text {
        text-align: center;
        font-size: 1.3rem;
        color: #475569;
        margin-bottom: 3.5rem;
        font-weight: 400;
        line-height: 1.8;
    }
    
    .card {
        background: #ffffff;
        border-radius: 12px;
        padding: 30px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        margin-bottom: 24px;
        height: 100%;
        transition: all 0.3s ease;
    }
    .card:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(59, 130, 246, 0.3);
        box-shadow: 0 10px 25px rgba(59, 130, 246, 0.1);
    }
    .card-icon {
        font-size: 2.8rem;
        margin-bottom: 20px;
    }
    .card-title {
        color: #0f172a;
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 16px;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 10px;
    }
    .card-text {
        color: #334155;
        line-height: 1.7;
        font-size: 1.05rem;
    }
    .highlight {
        color: #0284c7;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.title(texts.HOME_TITLE)
st.markdown(f"""
<div class='hero-text'>
    {texts.HOME_SUBTITLE}
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class='card'>
        <div class='card-icon'>🩺</div>
        <div class='card-title'>{texts.HOME_CARD_1_TITLE}</div>
        <div class='card-text'>{texts.HOME_CARD_1_TEXT}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='card'>
        <div class='card-icon'>📊</div>
        <div class='card-title'>{texts.HOME_CARD_2_TITLE}</div>
        <div class='card-text'>{texts.HOME_CARD_2_TEXT}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='card'>
        <div class='card-title'>{texts.HOME_CARD_3_TITLE}</div>
        <div class='card-text'>{texts.HOME_CARD_3_TEXT}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"<br><center><p style='color: #475569; font-size: 0.9rem;'>{texts.HOME_FOOTER}</p></center>", unsafe_allow_html=True)
