import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pydeck as pdk
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestRegressor
import time

# カスタムモジュールのインポート
from src.data_fetcher import fetch_estat_data, scrape_mhlw_hospital_data
from src.data_processor import integrate_and_clean_data
import src.ui_texts as texts

st.set_page_config(
    page_title="地域医療 構造分析システム",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# === 47都道府県 県庁所在地 緯度経度データ ===
PREF_COORDS = {
    "北海道": {"lat": 43.06417, "lon": 141.34694}, "青森県": {"lat": 40.82444, "lon": 140.74},
    "岩手県": {"lat": 39.70361, "lon": 141.1525}, "宮城県": {"lat": 38.26889, "lon": 140.87194},
    "秋田県": {"lat": 39.71861, "lon": 140.1025}, "山形県": {"lat": 38.24056, "lon": 140.36333},
    "福島県": {"lat": 37.75, "lon": 140.46778}, "茨城県": {"lat": 36.34139, "lon": 140.44667},
    "栃木県": {"lat": 36.56583, "lon": 139.88361}, "群馬県": {"lat": 36.39111, "lon": 139.06083},
    "埼玉県": {"lat": 35.85694, "lon": 139.64889}, "千葉県": {"lat": 35.60472, "lon": 140.12333},
    "東京都": {"lat": 35.68944, "lon": 139.69167}, "神奈川県": {"lat": 35.44778, "lon": 139.6425},
    "新潟県": {"lat": 37.90222, "lon": 139.02361}, "富山県": {"lat": 36.69528, "lon": 137.21139},
    "石川県": {"lat": 36.59444, "lon": 136.62556}, "福井県": {"lat": 36.06528, "lon": 136.22194},
    "山梨県": {"lat": 35.66389, "lon": 138.56833}, "長野県": {"lat": 36.65139, "lon": 138.18111},
    "岐阜県": {"lat": 35.39111, "lon": 136.72222}, "静岡県": {"lat": 34.97694, "lon": 138.38306},
    "愛知県": {"lat": 35.18028, "lon": 136.90667}, "三重県": {"lat": 34.73028, "lon": 136.50861},
    "滋賀県": {"lat": 35.00444, "lon": 135.86833}, "京都府": {"lat": 35.02139, "lon": 135.75556},
    "大阪府": {"lat": 34.68639, "lon": 135.52}, "兵庫県": {"lat": 34.69139, "lon": 135.18306},
    "奈良県": {"lat": 34.68528, "lon": 135.83278}, "和歌山県": {"lat": 34.22611, "lon": 135.1675},
    "鳥取県": {"lat": 35.50361, "lon": 134.23833}, "島根県": {"lat": 35.47222, "lon": 133.05056},
    "岡山県": {"lat": 34.66167, "lon": 133.935}, "広島県": {"lat": 34.39639, "lon": 132.45944},
    "山口県": {"lat": 34.18583, "lon": 131.47139}, "徳島県": {"lat": 34.06583, "lon": 134.55944},
    "香川県": {"lat": 34.34028, "lon": 134.04333}, "愛媛県": {"lat": 33.84167, "lon": 132.76611},
    "高知県": {"lat": 33.55972, "lon": 133.53111}, "福岡県": {"lat": 33.60639, "lon": 130.41806},
    "佐賀県": {"lat": 33.26333, "lon": 130.29889}, "長崎県": {"lat": 32.74472, "lon": 129.87361},
    "熊本県": {"lat": 32.78972, "lon": 130.74167}, "大分県": {"lat": 33.23806, "lon": 131.6125},
    "宮崎県": {"lat": 31.91111, "lon": 131.42389}, "鹿児島県": {"lat": 31.56028, "lon": 130.55806},
    "沖縄県": {"lat": 26.2125, "lon": 127.68111}
}

# === プレミアムCSS（自重しないフル改修仕様） ===
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Noto+Sans+JP:wght@300;400;500;700;900&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', 'Noto Sans JP', sans-serif; }
    .stApp { background-color: #f8fafc; color: #1e293b; } /* プレミアムホワイト */
    
    /* メインコンテンツ（サイドバー以外）のテキストカラーをネイビーに強制 */
    .main .stMarkdown p, .main .stMarkdown span, .main .stMarkdown li, 
    .main h1, .main h2, .main h3, .main h4, .main h5, .main h6, .main label,
    button[data-baseweb="tab"] p, button[data-baseweb="tab"] span { 
        color: #1e293b !important; 
    }
    div[data-testid="stAlert"] * { color: inherit !important; }
    
    /* ボタンのプレミアム化 */
    .stButton > button, .stDownloadButton > button {
        background-color: #ffffff !important;
        border: 1px solid #0ea5e9 !important;
        border-radius: 8px !important;
    }
    .stButton > button p, .stDownloadButton > button p {
        color: #0ea5e9 !important;
        font-weight: 600 !important;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background-color: #f0f9ff !important;
    }
    
    [data-testid="stMetricValue"] { 
        font-weight: 900 !important; 
        font-size: 2.8rem !important; 
        background: linear-gradient(135deg, #0284c7, #3b82f6, #0f172a);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: pulseText 3s infinite alternate;
    }
    
    @keyframes pulseText {
        0% { opacity: 0.9; text-shadow: 0 0 10px rgba(14,165,233,0.1); }
        100% { opacity: 1; text-shadow: 0 0 25px rgba(59,130,246,0.3); }
    }

    [data-testid="stSidebar"] { 
        background: #0f172a !important; 
        border-right: 1px solid #1e293b; 
    }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label, [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #f8fafc !important;
    }
    /* サイドバー内のボタン等は青文字を維持 */
    [data-testid="stSidebar"] .stDownloadButton > button p { color: #0ea5e9 !important; }
    
    /* データフレーム用装飾 */
    .element-container > div.stDataFrame {
        background: #ffffff;
        border-radius: 16px;
        padding: 15px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    }
    
    /* グラデーションタイトル */
    h1 {
        background: linear-gradient(to right, #0f172a, #3b82f6, #0ea5e9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        font-size: 3.2rem !important;
        margin-bottom: 0.2em;
        letter-spacing: -1.5px;
    }
    
    .glass-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
    
    .insight-box {
        background: linear-gradient(90deg, rgba(59, 130, 246, 0.05) 0%, rgba(14, 165, 233, 0.05) 100%);
        border-left: 4px solid #3b82f6;
        padding: 1.2rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


# === データロード ===
@st.cache_data(show_spinner="超多変量データをロードし、機械学習パイプラインを構築中...")
def load_data():
    df_estat = fetch_estat_data()
    df_mhlw = scrape_mhlw_hospital_data()
    df = integrate_and_clean_data(df_estat, df_mhlw)
    
    # 緯度経度
    df['lat'] = df['都道府県'].map(lambda x: PREF_COORDS.get(x, {}).get("lat", 35.6))
    df['lon'] = df['都道府県'].map(lambda x: PREF_COORDS.get(x, {}).get("lon", 139.7))
    return df

df = load_data()


# === サイドバー（分析の根幹設定） ===
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3003/3003114.png", width=70)
    st.markdown("## 🧠 ML Control Center")
    
    st.markdown("#### 1. 機械学習ターゲット (目的変数)")
    target_metric = st.selectbox("予測・分析の対象", ("平均医業利益率(%)", "平均病床利用率(%)"))
    
    st.markdown("---")
    st.markdown("#### 2. AIクラスタリング (PCA + K-Means)")
    n_clusters = st.slider("都道府県の分類数", 2, 6, 4)
    
    st.markdown("---")
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 多変量データマートDL (CSV)", data=csv, file_name='medical_datamart.csv', mime='text/csv', use_container_width=True)


# === メインヘッダー ===
st.title(texts.DASHBOARD_MAIN_TITLE)
st.markdown(texts.DASHBOARD_MAIN_SUBTITLE)

# === 機械学習パイプライン (RandomForest & PCA) ===
feature_cols = ["病院数", "一般病床数", "高齢化率(%)", "10万人あたり医師数", "一人当たり県民所得(万円)", "平均在院日数(日)"]
X = df[feature_cols].fillna(df[feature_cols].mean())
y = df[target_metric].fillna(df[target_metric].mean())

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca = PCA(n_components=2, random_state=42)
pca_components = pca.fit_transform(X_scaled)
df['PCA1'] = pca_components[:, 0]
df['PCA2'] = pca_components[:, 1]
evr = pca.explained_variance_ratio_

kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
df['Cluster'] = kmeans.fit_predict(X_scaled)
df['Cluster'] = df['Cluster'].astype(str)

rf_model = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=5)
rf_model.fit(X, y)
importances = rf_model.feature_importances_
df_importance = pd.DataFrame({"Feature": feature_cols, "Importance": importances}).sort_values(by="Importance", ascending=True)


# === タブによる究極のUX ===
tab1, tab2 = st.tabs([texts.TAB1_TITLE, texts.TAB2_TITLE])

# ---------------------------------------------------------
# Tab 1: 空間分析 & マクロ傾向
# ---------------------------------------------------------
with tab1:
    st.markdown(f'<div class="glass-box">\n{texts.TAB1_EXPLANATION.strip()}\n</div>', unsafe_allow_html=True)
    
    col_map, col_pca = st.columns([1, 1.2])
    
    with col_map:
        st.subheader(texts.TAB1_MAP_SUBTITLE)
        display_to_col = {
            "現役世代比率(高齢化率の逆転)": "高齢化率(%)",
            "病床回転効率(在院日数の逆転)": "平均在院日数(日)",
            "病院数": "病院数",
            "一般病床数": "一般病床数",
            "10万人あたり医師数": "10万人あたり医師数",
            "一人当たり県民所得(万円)": "一人当たり県民所得(万円)"
        }
        map_display = st.selectbox("高さにする指標を選んでください", list(display_to_col.keys()), index=3)
        map_metric = display_to_col[map_display]
        
        st.markdown(f'<div style="font-size: 0.85rem; color: #64748b; margin-bottom: 10px; line-height: 1.5;">\n{texts.get_map_hint(map_display, target_metric).strip()}\n</div>', unsafe_allow_html=True)
        
        if map_metric in ["高齢化率(%)", "平均在院日数(日)"]:
            df['safe_elev'] = df[map_metric].max() - df[map_metric] + df[map_metric].min()
        else:
            df['safe_elev'] = df[map_metric]
            
        df['safe_target'] = df[target_metric]
        
        if "一般病床数" in map_metric:
            e_scale = 1.0
        elif "病院数" in map_metric:
            e_scale = 200
        elif "所得" in map_metric:
            e_scale = 80
        elif "医師数" in map_metric:
            e_scale = 100
        elif "高齢化" in map_metric:
            e_scale = 3000
        else:
            e_scale = 1500
            
        column_layer = pdk.Layer(
            "ColumnLayer",
            data=df,
            get_position=["lon", "lat"],
            get_elevation='safe_elev',
            elevation_scale=e_scale,
            radius=12000,
            get_fill_color="[safe_target > 0 ? 14 : 255, safe_target > 0 ? 165 : 0, safe_target > 0 ? 233 : 100, 200]",
            pickable=True,
            auto_highlight=True,
        )
        r = pdk.Deck(layers=[column_layer], initial_view_state=pdk.ViewState(longitude=137.5, latitude=37.5, zoom=4.8, pitch=55), tooltip={"text": "{都道府県}\n" + map_display + "スコア: {safe_elev}\n実際の" + map_metric + ": {" + map_metric + "}\n" + target_metric + ": {safe_target}"}, map_style="light")
        st.pydeck_chart(r)
        
        st.markdown(f"#### 🏆 {map_display} ランキング")
        if map_metric in ["高齢化率(%)", "平均在院日数(日)"]:
            top3 = df.nsmallest(3, map_metric)[['都道府県', map_metric]]
            worst3 = df.nlargest(3, map_metric)[['都道府県', map_metric]]
        else:
            top3 = df.nlargest(3, map_metric)[['都道府県', map_metric]]
            worst3 = df.nsmallest(3, map_metric)[['都道府県', map_metric]]
            
        t_col1, t_col2 = st.columns(2)
        with t_col1:
            st.success("**トップ3（優良）**\n" + "\n".join([f"- 1位: {top3.iloc[0]['都道府県']} ({top3.iloc[0][map_metric]:.1f})", f"- 2位: {top3.iloc[1]['都道府県']} ({top3.iloc[1][map_metric]:.1f})", f"- 3位: {top3.iloc[2]['都道府県']} ({top3.iloc[2][map_metric]:.1f})"]))
        with t_col2:
            st.error("**ワースト3（課題）**\n" + "\n".join([f"- 45位: {worst3.iloc[2]['都道府県']} ({worst3.iloc[2][map_metric]:.1f})", f"- 46位: {worst3.iloc[1]['都道府県']} ({worst3.iloc[1][map_metric]:.1f})", f"- 47位: {worst3.iloc[0]['都道府県']} ({worst3.iloc[0][map_metric]:.1f})"]))

    with col_pca:
        st.subheader(texts.TAB1_PCA_SUBTITLE)
        fig_pca = px.scatter(
            df, x="PCA1", y="PCA2", color="Cluster", hover_name="都道府県",
            size="一般病床数", size_max=40,
            labels={"PCA1": f"第一主成分 (寄与率: {evr[0]*100:.1f}%)", "PCA2": f"第二主成分 (寄与率: {evr[1]*100:.1f}%)"},
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_pca.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#1e293b'))
        fig_pca.update_xaxes(showgrid=True, gridcolor='#e2e8f0')
        fig_pca.update_yaxes(showgrid=True, gridcolor='#e2e8f0')
        st.plotly_chart(fig_pca, use_container_width=True, theme=None)
        
        st.markdown("---")
        st.subheader(texts.TAB1_FEAT_SUBTITLE)
        st.markdown(texts.TAB1_FEAT_EXPLANATION, unsafe_allow_html=True)
        fig_imp = px.bar(df_importance, x="Importance", y="Feature", orientation='h', color="Importance", color_continuous_scale="Purpor")
        fig_imp.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#1e293b'))
        st.plotly_chart(fig_imp, use_container_width=True, theme=None)

# ---------------------------------------------------------
# Tab 2: 構造分析 & 政策シミュレーター
# ---------------------------------------------------------
with tab2:
    st.subheader(texts.TAB2_RADAR_SUBTITLE)
    st.markdown(texts.TAB2_RADAR_DESC, unsafe_allow_html=True)
    
    # JISコード順
    JIS_PREFS = ["北海道", "青森県", "岩手県", "宮城県", "秋田県", "山形県", "福島県", "茨城県", "栃木県", "群馬県", "埼玉県", "千葉県", "東京都", "神奈川県", "新潟県", "富山県", "石川県", "福井県", "山梨県", "長野県", "岐阜県", "静岡県", "愛知県", "三重県", "滋賀県", "京都府", "大阪府", "兵庫県", "奈良県", "和歌山県", "鳥取県", "島根県", "岡山県", "広島県", "山口県", "徳島県", "香川県", "愛媛県", "高知県", "福岡県", "佐賀県", "長崎県", "熊本県", "大分県", "宮崎県", "鹿児島県", "沖縄県"]
    valid_prefs = [p for p in JIS_PREFS if p in df['都道府県'].values]
    default_idx = valid_prefs.index("静岡県") if "静岡県" in valid_prefs else 0
    
    target_pref = st.selectbox("分析対象の都道府県を選択", valid_prefs, index=default_idx, key="radar_pref")
    
    # レーダーチャート用の正規化（偏差値 T-score に変換）
    radar_cols = ["一般病床数", "病院数", "10万人あたり医師数", "高齢化率(%)", "一人当たり県民所得(万円)", "平均在院日数(日)"]
    radar_mean = df[radar_cols].mean()
    radar_std = df[radar_cols].std()
    
    # 選択県の実際のデータ
    current_data = df[df['都道府県'] == target_pref].iloc[0]
    radar_target = current_data[radar_cols]
    
    col_rad1, col_rad2 = st.columns([1.3, 1])
    
    with col_rad2:
        st.markdown(f"### {target_pref} の課題とシミュレーション")
        
        # 強み・弱み分析の復元
        st.markdown("#### 📊 地域の強み・弱み（総合スコア）")
        
        # 現状のT-score計算をここで先に行う
        t_scores_base_tmp = 50 + 10 * (radar_target - radar_mean) / radar_std
        strengths = []
        weaknesses = []
        
        # 評価軸のラベルとポジティブ化（事前計算）
        display_labels_tmp = []
        plot_t_scores_tmp = []
        for col in radar_cols:
            t_val = t_scores_base_tmp[col]
            if col == "高齢化率(%)":
                display_labels_tmp.append("現役世代比率(高齢化率の逆転)")
                plot_t_scores_tmp.append(100 - t_val)
            elif col == "平均在院日数(日)":
                display_labels_tmp.append("病床回転効率(在院日数の逆転)")
                plot_t_scores_tmp.append(100 - t_val)
            elif col == "10万人あたり医師数":
                display_labels_tmp.append("医師の充実度")
                plot_t_scores_tmp.append(t_val)
            elif col == "一人当たり県民所得(万円)":
                display_labels_tmp.append("経済的豊かさ")
                plot_t_scores_tmp.append(t_val)
            elif col == "一般病床数":
                display_labels_tmp.append("病床インフラ規模")
                plot_t_scores_tmp.append(t_val)
            elif col == "病院数":
                display_labels_tmp.append("医療機関アクセス")
                plot_t_scores_tmp.append(t_val)
                
        for i, col in enumerate(radar_cols):
            score = plot_t_scores_tmp[i]
            label = display_labels_tmp[i]
            raw = radar_target[col]
            
            if score >= 55:
                strengths.append(f"- **{label}**: スコア {score:.1f}")
            elif score <= 45:
                weaknesses.append(f"- **{label}**: スコア {score:.1f}")
                
        if strengths:
            st.success("**【ストロングポイント】**\n\n" + "\n".join(strengths))
        if weaknesses:
            st.error("**【ウィークポイント（改善課題）】**\n\n" + "\n".join(weaknesses))
        if not strengths and not weaknesses:
            st.info("すべての項目が全国平均付近でバランスが取れています。")
            
        st.markdown("---")
        
        # 現在のターゲット指標（利益率など）
        st.markdown(f"**現在の {target_metric} : <span style='color:#38bdf8; font-size:1.5rem;'>{current_data[target_metric]:.2f}</span>**", unsafe_allow_html=True)
        st.markdown(texts.TAB2_SIM_EXPLANATION, unsafe_allow_html=True)
        
        # シミュレータースライダー
        st.markdown("#### 🎛️ パラメータ操作")
        with st.form("simulator_form"):
            sim_inputs = {}
            for feat in feature_cols:
                val = current_data[feat]
                # 変化の範囲を設定（最小〜最大）
                min_val = float(df[feat].min())
                max_val = float(df[feat].max())
                sim_inputs[feat] = st.slider(f"{feat}", min_val, max_val, float(val), key=f"sim_{feat}")
                
            submitted = st.form_submit_button("AIで試算する")
            
        # 予測の実行（モデルの予測誤差を相殺するため、現在値からの「変動幅」を計算して実数値に加算する）
        input_df = pd.DataFrame([sim_inputs])
        
        # ① 現在値のままモデルに入力したときのベース予測値
        base_input_df = pd.DataFrame([current_data[feature_cols].to_dict()])
        base_prediction = rf_model.predict(base_input_df)[0]
        
        # ② スライダー変更後の予測値
        raw_prediction = rf_model.predict(input_df)[0]
        
        # ③ モデルが予測した「変動幅（デルタ）」
        diff = raw_prediction - base_prediction
        
        # ④ 実際の現在値に変動幅を足して、最終的なシミュレーション結果とする
        prediction = current_data[target_metric] + diff
        
        st.markdown(f'<div class="insight-box">\n{texts.get_sim_result_text(target_metric, prediction, diff).strip()}\n</div>', unsafe_allow_html=True)

    with col_rad1:
        # T-score計算（現状）
        t_scores_base = 50 + 10 * (radar_target - radar_mean) / radar_std
        
        # T-score計算（シミュレーション後）
        sim_target = pd.Series(sim_inputs)
        t_scores_sim = 50 + 10 * (sim_target - radar_mean) / radar_std
        
        display_labels = []
        plot_t_scores_base = []
        plot_t_scores_sim = []
        
        for col in radar_cols:
            t_val_base = t_scores_base[col]
            t_val_sim = t_scores_sim[col]
            
            if col == "高齢化率(%)":
                display_labels.append("現役世代比率<br>(高齢化率の逆転)")
                plot_t_scores_base.append(100 - t_val_base)
                plot_t_scores_sim.append(100 - t_val_sim)
            elif col == "平均在院日数(日)":
                display_labels.append("病床回転効率<br>(在院日数の逆転)")
                plot_t_scores_base.append(100 - t_val_base)
                plot_t_scores_sim.append(100 - t_val_sim)
            elif col == "10万人あたり医師数":
                display_labels.append("医師の充実度")
                plot_t_scores_base.append(t_val_base)
                plot_t_scores_sim.append(t_val_sim)
            elif col == "一人当たり県民所得(万円)":
                display_labels.append("経済的豊かさ")
                plot_t_scores_base.append(t_val_base)
                plot_t_scores_sim.append(t_val_sim)
            elif col == "一般病床数":
                display_labels.append("病床インフラ規模")
                plot_t_scores_base.append(t_val_base)
                plot_t_scores_sim.append(t_val_sim)
            elif col == "病院数":
                display_labels.append("医療機関アクセス")
                plot_t_scores_base.append(t_val_base)
                plot_t_scores_sim.append(t_val_sim)
                
        radar_values_base = plot_t_scores_base + [plot_t_scores_base[0]]
        radar_values_sim = plot_t_scores_sim + [plot_t_scores_sim[0]]
        radar_labels = display_labels + [display_labels[0]]
        
        # 実数値（ホバー用）
        raw_values_base = radar_target.values.tolist()
        raw_values_base.append(raw_values_base[0])
        
        raw_values_sim = [sim_inputs[col] for col in radar_cols]
        raw_values_sim.append(raw_values_sim[0])
        
        original_cols = radar_cols + [radar_cols[0]]
        custom_data_base = [[raw, col] for raw, col in zip(raw_values_base, original_cols)]
        custom_data_sim = [[raw, col] for raw, col in zip(raw_values_sim, original_cols)]
        
        fig_radar = go.Figure()
        # 全国平均（偏差値50）
        fig_radar.add_trace(go.Scatterpolar(
            r=[50]*len(radar_labels), theta=radar_labels, fill='none', name='全国平均 (スコア50)',
            line=dict(color='gray', width=2, dash='dash')
        ))
        
        # シミュレーション後（変化がある場合のみハイライト表示）
        is_simulated = any([abs(b - s) > 0.1 for b, s in zip(plot_t_scores_base, plot_t_scores_sim)])
        if is_simulated:
            fig_radar.add_trace(go.Scatterpolar(
                r=radar_values_sim, theta=radar_labels, fill='toself', name='シミュレーション後',
                customdata=custom_data_sim,
                hovertemplate='<b>%{theta}</b><br>シミュレーション後スコア: %{r:.1f}<br>設定値: %{customdata[0]:.1f}<extra></extra>',
                line=dict(color='#f472b6', width=3, dash='dot'), fillcolor='rgba(244, 114, 182, 0.2)'
            ))
            
        # 選択県（現状）
        fig_radar.add_trace(go.Scatterpolar(
            r=radar_values_base, theta=radar_labels, fill='toself' if not is_simulated else 'none', name=f'{target_pref} (現状)',
            customdata=custom_data_base,
            hovertemplate='<b>%{theta}</b><br>現状スコア: %{r:.1f}<br>実際の%{customdata[1]}: %{customdata[0]:.1f}<extra></extra>',
            line=dict(color='#0ea5e9', width=3), fillcolor='rgba(14, 165, 233, 0.4)'
        ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[20, 80], tickvals=[30, 40, 50, 60, 70])),
            showlegend=True, paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#1e293b', size=14)
        )
        
        st.plotly_chart(fig_radar, use_container_width=True, theme=None)
        
        st.markdown("#### 🚨 現状の構造的リスク診断")
        # 自動診断ロジック（ui_texts.pyから参照）
        if radar_target["一般病床数"] / radar_mean["一般病床数"] > 1.2:
            st.error(texts.MSG_BED_OVER)
        else:
            st.success(texts.MSG_BED_OK)
            
        if radar_target["10万人あたり医師数"] / radar_mean["10万人あたり医師数"] < 0.8:
            st.error(texts.MSG_DOC_LACK)
            
        if radar_target["平均在院日数(日)"] / radar_mean["平均在院日数(日)"] > 1.2:
            st.error(texts.MSG_LOS_LONG)
