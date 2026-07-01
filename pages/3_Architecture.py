import streamlit as st
import src.ui_texts as texts

st.set_page_config(
    page_title="Architecture - システム設計とコード解説",
    page_icon="💻",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Noto+Sans+JP:wght@300;400;500;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', 'Noto Sans JP', sans-serif; }
    .stApp { background-color: #f8fafc; color: #1e293b; }
    
    /* メインコンテンツ（サイドバー以外）のテキストカラーを強制 */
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
    
    .expander-header {
        font-weight: 600;
        color: #0369a1;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

st.title(texts.ARCH_TITLE)

st.markdown(f"""
<div class="content-box">
{texts.ARCH_INTRO}
</div>
""", unsafe_allow_html=True)

st.markdown("## システム・アーキテクチャ図（機能別詳細）")
st.markdown("各フェーズのアコーディオンを展開すると、JIS規格に準拠した詳細な処理フロー（データフロー、条件分岐、ループ処理）を確認できます。")

import streamlit.components.v1 as components

def render_mermaid(mermaid_string, height=500):
    mermaid_code = mermaid_string.replace("```mermaid", "").replace("```", "").strip()
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ background-color: #ffffff; margin: 0; padding: 20px; }}
            .mermaid {{ background-color: #ffffff; font-family: 'Inter', sans-serif; overflow: auto; }}
            .mermaid svg {{ min-width: 800px !important; height: auto !important; }}
        </style>
    </head>
    <body>
        <div class="mermaid">{mermaid_code}</div>
        <script type="module">
            import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
            mermaid.initialize({{ startOnLoad: true, theme: 'default' }});
        </script>
    </body>
    </html>
    """
    components.html(html_code, height=height, scrolling=True)

with st.expander("▶ 【フェーズ1】データ取得・前処理サブシステム", expanded=True):
    render_mermaid(texts.ARCH_MERMAID_1, height=600)

with st.expander("▶ 【フェーズ2】統計変換・機械学習サブシステム", expanded=False):
    render_mermaid(texts.ARCH_MERMAID_2, height=550)

with st.expander("▶ 【フェーズ3】UI描画・シミュレーションサブシステム", expanded=False):
    render_mermaid(texts.ARCH_MERMAID_3, height=600)


st.markdown("---")
st.markdown("## Code Deep Dive (Toe-to-Head)")
st.markdown("各アコーディオンを展開すると、実際のPythonコードとその処理意図（エンジニアリングの工夫）を確認できます。")

expander_data = [
    (texts.ARCH_EXP_1_TITLE, texts.ARCH_EXP_1_CODE, texts.ARCH_EXP_1_TEXT),
    (texts.ARCH_EXP_2_TITLE, texts.ARCH_EXP_2_CODE, texts.ARCH_EXP_2_TEXT),
    (texts.ARCH_EXP_3_TITLE, texts.ARCH_EXP_3_CODE, texts.ARCH_EXP_3_TEXT),
    (texts.ARCH_EXP_4_TITLE, texts.ARCH_EXP_4_CODE, texts.ARCH_EXP_4_TEXT),
    (texts.ARCH_EXP_5_TITLE, texts.ARCH_EXP_5_CODE, texts.ARCH_EXP_5_TEXT),
    (texts.ARCH_EXP_6_TITLE, texts.ARCH_EXP_6_CODE, texts.ARCH_EXP_6_TEXT),
    (texts.ARCH_EXP_7_TITLE, texts.ARCH_EXP_7_CODE, texts.ARCH_EXP_7_TEXT),
    (texts.ARCH_EXP_8_TITLE, texts.ARCH_EXP_8_CODE, texts.ARCH_EXP_8_TEXT),
]

for title, code, text in expander_data:
    with st.expander(title):
        st.markdown(f"**【コード解説】**\n\n{text}")
        st.code(code.strip(), language='python')
