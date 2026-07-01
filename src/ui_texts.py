# ========================================================================
# UIテキスト管理ファイル (ui_texts.py)
# ========================================================================
# このファイルは、アプリ上で表示される日本語の文章を一元管理するためのファイルです。
# プログラミングの知識がなくても、ここの文章を「そのまま」書き換えるだけで、
# アプリ画面上の文言がすべて自動で切り替わります。
# 注意: 文章を囲んでいる「\"\"\"」や「f\"\"\"」の記号は消さないようにしてください。
# ========================================================================


# ------------------------------------------------------------------------
# 1. トップページ (app.py) のテキスト
# ------------------------------------------------------------------------

HOME_TITLE = "Healthcare Economics Intelligence"
HOME_SUBTITLE = "計量経済学および医療経済学の視点から、医療資源と地域医療データを分析・可視化するための研究支援プラットフォーム"
HOME_FOOTER = "Developed for the Presentation of Health Economics and Econometrics Seminar"

HOME_CARD_1_TITLE = "Research Background：地域医療を取り巻く課題"

HOME_CARD_1_TEXT = """
日本の医療提供体制は、少子高齢化の進行や人口構造の変化を背景として、大きな転換期を迎えています。医療需要の地域差や医療従事者の偏在に加え、人口減少地域では病床利用率の低下など、地域医療の持続可能性に関わる課題が顕在化しています。<br><br>
近年では、単に医療資源を増やすのではなく、<span class="highlight">地域の人口動態や医療需要を踏まえ、限られた医療資源をいかに効率的かつ持続的に配分するか</span>が重要な政策課題となっています。
"""

HOME_CARD_2_TITLE = "Research Approach：計量経済学による分析"

HOME_CARD_2_TEXT = """
本プラットフォームでは、「限られた医療資源をどのように配置することが地域医療の持続可能性に寄与するのか」という問題意識のもと、<span class="highlight">計量経済学およびデータサイエンスの手法</span>を用いて分析を行います。<br><br>
政府統計（e-Stat）をはじめとする公開データを活用し、病床数、医師数、平均在院日数、人口構造などの指標と、医療機関の経営指標との関係性を定量的に把握することで、データに基づく政策立案（EBPM）や地域医療の課題分析への応用可能性を検討します。
"""

HOME_CARD_3_TITLE = "Research Platform：分析・可視化ダッシュボード"

HOME_CARD_3_TEXT = """
本システムは、医療経済データの可視化と探索的データ分析を支援するための研究用プラットフォームです。<br><br>

<ul>
    <li><strong>次元削減（PCA）</strong>：複数の社会経済指標から特徴的な構造を把握します。</li>
    <li><strong>特徴量分析（Feature Importance）</strong>：各指標が分析対象に与える影響度を検討します。</li>
    <li><strong>シミュレーション機能（What-If Analysis）</strong>：条件を変更した場合の変化を試験的に確認します。</li>
</ul>
本研究では、これらの機能を通じて、医療経済データの理解促進および今後の研究・政策検討への活用可能性を探ります。左側サイドバーの <strong>「1 Dashboard」</strong> から分析画面へ移動してください。
"""


# ------------------------------------------------------------------------
# 2. ダッシュボード (1_Dashboard.py) のテキスト
# ------------------------------------------------------------------------

DASHBOARD_MAIN_TITLE = "Healthcare Economics Analysis Platform"
DASHBOARD_MAIN_SUBTITLE = "統計学およびPythonを活用し、医療経済データの可視化と探索的分析を行うための研究支援プラットフォーム。"

# Tab 1: 空間分析 & マクロ傾向

TAB1_TITLE = "🌐 空間分析 & マクロ傾向"

TAB1_EXPLANATION = """ <strong>💡 主成分分析（Principal Component Analysis）</strong><br>
病床数、高齢化率、医師数など、複数の指標に含まれる情報を集約し、都道府県ごとの医療提供体制の特徴を二次元空間上に可視化しています。<br>
右側の散布図において距離が近い都道府県は、人口構造や医療資源の配置状況において類似した特徴を有している可能性を示しています。
"""

TAB1_MAP_SUBTITLE = "🌐 医療経済データの空間可視化"

def get_map_hint(map_metric, target_metric):
    # 各指標の経済学的・医療的意味を一言で解説
    hints = {
        "現役世代比率(高齢化率の逆転)": "数値が大きいほど現役世代の割合が高く、将来の医療費負担を支える経済的基盤が安定していることを示します。",
        "病床回転効率(在院日数の逆転)": "数値が大きいほど入院期間が短く、限られた病床（ベッド）を効率よく回転させて多くの患者を受け入れていることを示します。",
        "病院数": "数値が大きいほど医療機関へのアクセス機会が多く、患者が適切な医療を受けやすい環境が整っていることを示します。",
        "一般病床数": "数値が大きいほど地域全体の入院受け入れキャパシティが大きい反面、過剰なインフラ投資による非効率化の懸念も存在します。",
        "10万人あたり医師数": "数値が大きいほど人口に対する医師の配置が手厚く、高度な医療提供や勤務医の負担軽減が期待できる状態を示します。",
        "一人当たり県民所得(万円)": "数値が大きいほど地域の経済水準が高く、自由診療への購買力や医療インフラへの投資余力が大きいことを示します。"
    }
    
    meaning = hints.get(map_metric, "数値が大きいほど、そのリソースが豊富であることを示します。")
        
    return f""" <strong>👀 マップの見方:</strong><br>
    柱の高さ：<strong>{map_metric}</strong> の大きさを示します。<br>
    <span style="color:#0ea5e9;">💡 {meaning}</span><br>
    柱の色：<strong>{target_metric}</strong> の水準を示します。<br>
    指標間の分布状況を確認することで、地域ごとの特徴や傾向を探索的に把握することができます。
    """

TAB1_PCA_SUBTITLE = "🧬 主成分分析（PCA）による構造可視化"

TAB1_FEAT_SUBTITLE = "📈 AI変数重要度分析（マクロ要因）"

TAB1_FEAT_EXPLANATION = """ <strong>💡 特徴量分析（Random Forest Feature Importance）</strong><br>
複数の変数間に存在する複雑な関係性を把握するため、機械学習モデル（Random Forest）を用いて各指標の重要度を分析しています。<br>
全国レベルでどの医療・経済指標が目的変数に強く影響を与えているか、マクロな要因を探索的に確認できます。
"""

# Tab 2: 構造分析 & 政策シミュレーション

TAB2_TITLE = "🎯 構造分析 & 政策シミュレーター"

TAB2_RADAR_SUBTITLE = "🎯 都道府県別 構造分析レーダーチャート"

TAB2_RADAR_DESC = "選択した都道府県の医療経済データについて、全国平均を50（偏差値）としたレーダーチャートを描画します。<br>※すべての指標を「数値が大きい（外側に広がる）ほど良好な状態」になるように調整しています。"

TAB2_SIM_SUBTITLE = "🎛️ 政策シミュレーション（What-If 分析）"

TAB2_SIM_EXPLANATION = """ <strong>💡 インタラクティブ・シミュレーション</strong><br>
左のレーダーチャートで発見した「平均を下回っている指標（弱み）」を改善した場合、目的変数（利益率等）がどのように変化するかをシミュレーションします。<br>
スライダーを動かすと、リアルタイムでレーダーチャートの形状（シミュレーション後の姿）が更新され、予測結果が計算されます。
"""

def get_sim_result_text(target_metric, prediction, diff):
    color = "#f472b6" if diff < 0 else "#4ade80"
    return f""" <strong>🎯 シミュレーション結果</strong><br>
    改善後の {target_metric} の予測値: <span style="font-size:1.8rem; color:#0ea5e9; font-weight:800;">{prediction:.2f}</span> 
    （現状からの変動: <strong style='color:{color};'>{diff:+.2f} pt</strong>）
    """

TAB3_RADAR_DESC = "選択した都道府県の各種指標を、全国平均を「1.0」とした相対値で表示します。指標ごとの特徴や偏りを視覚的に把握するための参考情報として利用できます。"

TAB3_ASSESSMENT_TITLE = "医療資源配置に関する参考指標"

MSG_BED_OVER = "⚠️ **病床数が全国平均を上回る地域**\n\n全国平均と比較して病床数が多い状況です。人口動態や医療需要との関係を踏まえ、病床利用状況や経営効率について追加的な検討が必要となる可能性があります。"

MSG_BED_OK = "✅ **相対的に均衡した医療資源配置**\n\n全国平均と比較して大きな偏りは見られず、医療資源配置は相対的に安定した水準にあります。"

MSG_DOC_LACK = "🚨 **医師数が相対的に少ない地域**\n\n全国平均と比較して医師数が少ない状況です。医療提供体制や地域医療への影響について、さらなる分析が必要となる可能性があります。"

MSG_LOS_LONG = "📉 **平均在院日数が長い地域**\n\n平均在院日数が全国平均を上回っています。地域の医療需要や病床機能の違いなど、複数の要因が関係している可能性があり、追加的な検討が必要です。"


# ------------------------------------------------------------------------
# 3. メソドロジー (2_Methodology.py) のテキスト
# ------------------------------------------------------------------------

METHODOLOGY_TITLE = "Methodology：分析手法と理論的背景"

METHODOLOGY_INTRO = """
本ダッシュボードは、計量経済学およびデータサイエンスの手法を活用し、医療分野における地域差や構造的特徴を可視化することを目的として設計されています。<br>
単なる記述統計による現状把握にとどまらず、多変量解析および機械学習手法を組み合わせることで、医療経営や政策立案に資する客観的な分析基盤の構築を目指しています。<br>
本ページでは、分析に用いたデータおよび各手法の概要について説明します。
"""

METHODOLOGY_SEC1_TITLE = "## Phase 1: 課題設定とデータ基盤（医療経済学の視点）"

METHODOLOGY_SEC1_TEXT = """
医療システムは「インフラ（病床や病院の数）」「経済力（県民所得）」「社会的負担（高齢化率や平均在院日数）」といった様々な要素が複雑に絡み合って成立しています。<br>
これらを客観的かつ定量的に評価するため、本システムでは政府統計の総合窓口（e-Stat）が提供するオープンデータAPIを利用し、多変量データを自動取得するデータパイプラインをPythonを用いて構築しています。<br>
これにより、分析の再現性を担保しつつ、最新の統計データに基づく客観的な現状把握を可能にしています。

<div class="formula">
endpoint = "http://api.e-stat.go.jp/rest/3.0/app/json/getStatsData"<br>
params = { "appId": "API_KEY", "statsDataId": "0003027788" }
</div>
"""

METHODOLOGY_SEC2_TITLE = "## Phase 2: 記述統計と相対評価（統計学の基礎：標準化）"

METHODOLOGY_SEC2_TEXT = """
取得したデータには、「一般病床数（床）」と「高齢化率（％）」のように単位もスケールも全く異なる指標が混在しています。<br>
これらを同一の基準で比較・評価するため、本システムでは記述統計の基礎である<strong>「標準化」</strong>を用いて、全指標を平均50・標準偏差10の<strong>偏差値（T-score）</strong>に変換しています。

<div class="formula">
T-score = 50 + 10 × (X - μ) / σ
</div>

さらに、レーダーチャートによる視覚的な直感性（外側に広がるほど、各指標の相対的な水準が高いことを示す）を担保するため、「高齢化率」や「平均在院日数」といった「数値が小さい方が良い（あるいは負担が少ない）」とされる政策的・経営的な観点から、数値が小さい方が望ましいと考えられる指標については、Python上でスコアの反転処理（<code>100 - T-score</code>）を行っています。
"""

METHODOLOGY_SEC3_TITLE = "## Phase 3: 構造の俯瞰と次元圧縮（応用統計：主成分分析 / PCA）"

METHODOLOGY_SEC3_TEXT = """
各都道府県のレーダーチャートを見れば個別の強み・弱みは分かりますが、日本全国47都道府県の「全体的な傾向」を一覧するには情報量が多すぎます。<br>
そこで、本システムでは<strong>主成分分析（Principal Component Analysis：PCA）</strong>を用いて次元圧縮を行っています。<br><br>

相関の強い変数群を統合し、6次元のデータを2次元空間へと次元圧縮することで、「似たような構造的課題を持つ地域群（クラスタ）」を可視化しています。これにより、単一指標では把握が難しいマクロな地域構造を直感的に捉えることが可能となります。
"""

METHODOLOGY_SEC4_TITLE = "## Phase 4: 非線形モデリングと要因分析（機械学習の導入：Random Forest）"

METHODOLOGY_SEC4_TEXT = """
マクロな地域構造を把握した上で、次の課題は「では、これらの構造的要因は、最終的な『平均医業利益率』にどう影響するのか？」を解明することです。<br>
医療分野のデータでは、変数が相互に複雑な影響を及ぼし合っているため（例：高齢化率が高い地域では平均在院日数も長くなる等）、単純な重回帰分析などの線形モデルでは関係性を十分に捉えきれません。<br><br>

そこで本システムでは、非線形な関係にも対応できる機械学習手法である<strong>Random Forest</strong>（多数の決定木を用いるアンサンブル学習手法）を採用しています。<br>
モデルの学習過程から<strong>特徴量重要度（Feature Importance）</strong>を算出し、「結果に対して相対的に影響度の高い要因は何か？」を定量的に評価しています。

<div class="formula">
Y_pred = (1/K) * Σ Tree_k(X)
</div>
"""

METHODOLOGY_SEC5_TITLE = "## Phase 5: 実践的シミュレーション手法（実装の工夫：デルタ加算方式）"

METHODOLOGY_SEC5_TEXT = """
このAIモデルを実際の政策シミュレーター（What-If 分析）として用いる際、大きな技術的課題があります。それは、モデル特有の<strong>「予測誤差（残差：Residuals）」</strong>の存在です。<br>
単にスライダーの値をRandom Forestモデルに入力して「生の予測値」を表示すると、パラメータを一切変更していない初期状態であるにも関わらず、シミュレーション結果が現実の実績値とズレてしまい、分析への信頼性を大きく損ないます。

これを防ぐため、本システムでは生予測値をそのまま使うのではなく、<strong>「ベース予測値からの変動幅（デルタ）」のみを抽出し、現実の実績値に足し合わせる</strong>という残差補正ロジック（アンカリング）を実装しています。

<div class="formula">
① 現在値でのベース予測と、操作後の新規予測をそれぞれ実行<br>
base_pred = rf_model.predict( current_inputs )<br>
new_pred = rf_model.predict( simulated_inputs )<br><br>
② モデルが予測した「変動幅（Delta）」を算出<br>
delta = new_pred - base_pred<br><br>
③ 現実の数値にDeltaを加算<br>
final_simulation_result = actual_current_target + delta<br>
</div>

これにより、初期状態では必ず「変動 0.00pt」となり、シミュレーション結果が現実の観測値との整合性を保ちながら、政策変更による相対的な変化量を直感的に把握できるシミュレーション環境を実現しています。
"""

METHODOLOGY_SEC6_TITLE = "## Phase 6: 本研究の意義と今後の展望"

METHODOLOGY_SEC6_TEXT = """
以上のように、本システムは、医療経済学の課題意識を出発点とし、統計学、機械学習および情報技術を統合することで、地域医療の構造的特徴を客観的に分析することを目的としています。<br>
なお、本システムの分析結果は意思決定を支援するための参考情報であり、最終的な政策判断や経営判断においては、各地域の制度的・社会的背景を踏まえた総合的な検討が必要となります。
"""

# ------------------------------------------------------------------------
# 4. コードアーキテクチャ (3_Architecture.py) のテキスト
# ---------------------------------------------------------

ARCH_TITLE = "💻 Code & Architecture"

ARCH_INTRO = """
本ダッシュボードは、ただ結果を表示するだけの静的な画面ではありません。<br>
外部APIからのデータフェッチ、データの前処理、Scikit-learnによる機械学習モデリング、そしてStreamlitとPlotly/PyDeckを用いた高度なインタラクティブ可視化まで、プロのデータサイエンティスト・エンジニアが実務で用いるフルスタックのデータパイプラインが1つのシステム内で完結して稼働しています。<br><br>
このページでは、本システムの**「データ処理の足先から、画面描画の頭頂部まで（Toe-to-Head）」**の全アーキテクチャ設計と、その中核を担うPythonコードの実装意図を公開・解説します。
"""

ARCH_MERMAID_1 = """
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'fontFamily': 'Noto Sans JP'}}}%%
graph TD
    classDef default fill:#ffffff,stroke:#333333,stroke-width:1.5px,color:#111111;
    classDef terminal fill:#f8fafc,stroke:#333333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef io fill:#e0f2fe,stroke:#0369a1,stroke-width:1.5px;
    classDef process fill:#ffffff,stroke:#333333,stroke-width:1.5px;
    classDef decision fill:#fffbeb,stroke:#b45309,stroke-width:1.5px;
    classDef loop fill:#fce7f3,stroke:#be185d,stroke-width:1.5px;
    classDef subroutine fill:#f4f4f5,stroke:#3f3f46,stroke-width:2px;
    classDef db fill:#f0fdf4,stroke:#15803d,stroke-width:1.5px;

    S1([システム起動]):::terminal --> P1[APIエンドポイントURL文字列の構築]:::process
    P1 --> P2[e-Stat APIへHTTP GETリクエスト送信]:::process
    P2 --> DB1[(外部政府統計データベース)]:::db
    DB1 -.-> IO1[/JSON形式レスポンスデータ/]:::io
    IO1 --> P3[JSONデータのパースおよびキー抽出]:::process
    P3 --> L1{{ループ開始: 取得した全要素数分繰り返す}}:::loop
    L1 --> P4[要素内から都道府県コードおよび指標値を抽出]:::process
    P4 --> D1{全国の合算データか?}:::decision
    D1 -- Yes --> L1E{{ループ終端}}:::loop
    D1 -- No --> P5[都道府県名の表記ゆれ名寄せクレンジング処理]:::process
    P5 --> P6[内部メモリ上の辞書型リストへレコード追加]:::process
    P6 --> L1E
    L1E -- 次の要素へ --> L1
    L1E -- 全要素完了 --> P7[辞書型リストからPandas DataFrameへの型変換処理]:::process
    P7 --> IO2[/内部統合データセット/]:::io
```
"""

ARCH_MERMAID_2 = """
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'fontFamily': 'Noto Sans JP'}}}%%
graph TD
    classDef default fill:#ffffff,stroke:#333333,stroke-width:1.5px,color:#111111;
    classDef terminal fill:#f8fafc,stroke:#333333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef io fill:#e0f2fe,stroke:#0369a1,stroke-width:1.5px;
    classDef process fill:#ffffff,stroke:#333333,stroke-width:1.5px;
    classDef decision fill:#fffbeb,stroke:#b45309,stroke-width:1.5px;
    classDef loop fill:#fce7f3,stroke:#be185d,stroke-width:1.5px;
    classDef subroutine fill:#f4f4f5,stroke:#3f3f46,stroke-width:2px;
    classDef db fill:#f0fdf4,stroke:#15803d,stroke-width:1.5px;

    IO2[/内部統合データセット/]:::io --> P8[StandardScalerによる平均0・分散1へのZスコア標準化処理]:::process
    P8 --> P9[偏差値算出処理: 50 + 10 × Zスコア]:::process
    P9 --> L2{{ループ開始: 全6指標分繰り返す}}:::loop
    L2 --> D2{値が小さいほど優良とされる<br>ネガティブ指標か? 例:高齢化率}:::decision
    D2 -- Yes --> P10[スコア反転処理: 100 - 偏差値]:::process
    D2 -- No --> P11[そのままの値を維持]:::process
    P10 --> L2E{{ループ終端}}:::loop
    P11 --> L2E
    L2E -- 次の指標へ --> L2
    L2E -- 全指標完了 --> IO3[/標準化・正規化済みデータ群/]:::io
    
    IO3 --> P12[[主成分分析/PCA 実行サブルーチン]]:::subroutine
    P12 --> IO4[/第1・第2主成分スコア/]:::io
    
    IO3 --> P13[[K-Meansクラスタリング 実行サブルーチン]]:::subroutine
    P13 --> IO5[/クラスタ分類ラベル/]:::io
    
    IO3 --> P14[[RandomForestモデル学習 実行サブルーチン]]:::subroutine
    P14 --> IO6[/特徴量重要度データ/]:::io
```
"""

ARCH_MERMAID_3 = """
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'fontFamily': 'Noto Sans JP'}}}%%
graph TD
    classDef default fill:#ffffff,stroke:#333333,stroke-width:1.5px,color:#111111;
    classDef terminal fill:#f8fafc,stroke:#333333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef io fill:#e0f2fe,stroke:#0369a1,stroke-width:1.5px;
    classDef process fill:#ffffff,stroke:#333333,stroke-width:1.5px;
    classDef decision fill:#fffbeb,stroke:#b45309,stroke-width:1.5px;
    classDef loop fill:#fce7f3,stroke:#be185d,stroke-width:1.5px;
    classDef subroutine fill:#f4f4f5,stroke:#3f3f46,stroke-width:2px;
    classDef db fill:#f0fdf4,stroke:#15803d,stroke-width:1.5px;

    IO4[/第1・第2主成分スコア/]:::io --> P15[散布図描画処理: Plotly Graph Objects]:::process
    IO5[/クラスタ分類ラベル/]:::io --> P15
    P15 --> IO7[/マクロ傾向分析ダッシュボード出力/]:::io
    
    IO3[/標準化・正規化済みデータ群/]:::io --> P16[PyDeckライブラリによる3D空間マップ構築処理]:::process
    P16 --> D3{ユーザが選択した指標の<br>データスケール判定}:::decision
    D3 -- 高齢化率等 %表記 --> P17[高さスケール倍率: 3000 設定]:::process
    D3 -- 施設数等 百単位 --> P18[高さスケール倍率: 200 設定]:::process
    D3 -- 病床数等 万単位 --> P18_2[高さスケール倍率: 1.0 設定]:::process
    P17 --> P19[ColumnLayerオブジェクト生成および描画]:::process
    P18 --> P19
    P18_2 --> P19
    P19 --> IO8[/3D空間構造分析ダッシュボード出力/]:::io
    
    IO8 --> L3{{イベント待機: ユーザのUI操作}}:::loop
    L3 --> IO9[/スライダーUIからのパラメータ入力/]:::io
    IO9 --> D4{AIで試算する<br>送信ボタンが押下されたか?}:::decision
    D4 -- No --> L3
    D4 -- Yes --> P20[パラメータ操作なし状態でのベース予測処理実行]:::process
    P20 --> P21[操作後パラメータを用いた新規予測処理実行]:::process
    P21 --> P22[変動幅算出処理: Delta = 新規予測値 - ベース予測値]:::process
    P22 --> P23[最終シミュレーション値算出処理: 実績値 + Delta]:::process
    P23 --> P24[2層オーバーレイによるレーダーチャート動的描画処理]:::process
    P24 --> IO10[/シミュレーション結果画面出力/]:::io
    IO10 --> L3
```
"""

ARCH_EXP_1_TITLE = "Step 1: データ取得と前処理（API連携とPandas）"
ARCH_EXP_1_CODE = """
def _fetch_estat_api_data(app_id, stats_id, value_col_name):
    # e-StatのAPIエンドポイントを構築
    url = f"http://api.e-stat.go.jp/rest/3.0/app/json/getStatsData?appId={app_id}&statsDataId={stats_id}"
    res = requests.get(url, timeout=15)
    data = res.json()
    
    # JSON構造の深い階層から値(VALUE)とメタデータ(CLASS_OBJ)を抽出
    stat_data = data["GET_STATS_DATA"]["STATISTICAL_DATA"]
    values = stat_data["DATA_INF"]["VALUE"]
    class_objs = stat_data["CLASS_INF"]["CLASS_OBJ"]
    
    parsed_data = []
    for v in values:
        # 都道府県コードや年度コードを突合してPandasに変換可能な辞書リストを作成
        pref_code = v.get(f"@{pref_class_id}")
        val = v.get("$")
        pref_name = pref_mapping.get(pref_code, "")
        
        # '東京' -> '東京都' のような表記揺れを吸収するクレンジング関数を適用済み
        if pref_name and pref_name != '全国':
            num_val = float(val.replace(',', ''))
            parsed_data.append({"都道府県": pref_name, value_col_name: num_val})
            
    # Pandas DataFrame化し、年度でフィルタリングした結果を返す
    return pd.DataFrame(parsed_data)
"""
ARCH_EXP_1_TEXT = "単なるCSV読み込みではなく、`requests`ライブラリを用いて官公庁のAPIから直接JSONを取得しています。ネストの深いJSONデータを解析し、辞書型（dict）のリストから`pd.DataFrame`を生成するプロセスは、モダンなデータエンジニアリングの基本中の基本です。"

ARCH_EXP_2_TITLE = "Step 2: 記述統計と偏差値（T-score）計算"
ARCH_EXP_2_CODE = """
# scikit-learnを用いたZスコア（平均0, 標準偏差1）への標準化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# numpyベクトル演算による全県一括での偏差値（T-score: 平均50, 標準偏差10）変換
t_scores = 50 + 10 * X_scaled

# Pandas DataFrameに格納
df_t_scores = pd.DataFrame(t_scores, columns=feature_cols)

# （抜粋）レーダーチャート表示時の反転処理
if col == "高齢化率(%)":
    display_labels_tmp.append("現役世代比率(高齢化率の逆転)")
    # 数値が小さい方が良い指標は 100 - T-score で反転させる
    plot_t_scores_tmp.append(100 - t_val)
"""
ARCH_EXP_2_TEXT = "For文を使わずにNumPyの行列演算（ブロードキャスト）を用いることで、47都道府県×6指標の標準化を一瞬で完了させています。また、後の可視化を見越して「ネガティブ指標のT-score反転」をPythonのロジックレベルで組み込んでいます。"

ARCH_EXP_3_TITLE = "Step 3: 主成分分析（PCA）とクラスタリング"
ARCH_EXP_3_CODE = """
# 6次元のデータを2次元に圧縮（PCA）
pca = PCA(n_components=2, random_state=42)
pca_components = pca.fit_transform(X_scaled)
df['PCA1'] = pca_components[:, 0]
df['PCA2'] = pca_components[:, 1]

# K-Meansによるクラスタリング（類似地域のグループ化）
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df['Cluster'] = kmeans.fit_predict(X_scaled)
df['Cluster'] = df['Cluster'].astype(str) # Plotlyで離散色として扱うため文字列にキャスト
"""
ARCH_EXP_3_TEXT = "相関の強い変数をまとめて新たな軸を作るPCAと、K-Meansクラスタリングを`scikit-learn`を用いて実装しています。ここで得られた`PCA1`, `PCA2`の座標データと`Cluster`ラベルが、タブ1のマクロ分析（散布図）の描画ソースになります。"

ARCH_EXP_4_TITLE = "Step 4: Random Forest回帰モデルの学習"
ARCH_EXP_4_CODE = """
# 決定木を100本構築し、深さを5に制限したRandom Forest回帰モデルを定義
rf_model = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=5)

# 説明変数X（6指標）から目的変数y（利益率）を予測するように学習（Fit）
rf_model.fit(X, y)

# モデル構築過程で計算された「特徴量重要度」を抽出
importances = rf_model.feature_importances_
df_importance = pd.DataFrame({
    "Feature": feature_cols, 
    "Importance": importances
}).sort_values(by="Importance", ascending=True)
"""
ARCH_EXP_4_TEXT = "非線形な要因分析と、シミュレーターの推論エンジンとなるAI（Random Forest）の心臓部です。実務では過学習を防ぐために交差検証等を行いますが、ここではダッシュボードの裏側で動的に`.fit()`を行い、即座に`feature_importances_`を取り出してグラフ化しています。"

ARCH_EXP_5_TITLE = "Step 5: PyDeckによる3D空間マッピングのスケール調整"
ARCH_EXP_5_CODE = """
# 桁が大きく異なる指標を同じマップ上に綺麗に表示するための動的スケール調整
if "一般病床数" in map_metric:
    e_scale = 1.0       # 値が数万オーダーなのでそのまま
elif "病院数" in map_metric:
    e_scale = 200       # 値が数百オーダーなので200倍
elif "医師数" in map_metric:
    e_scale = 100       # 値が数百オーダーなので100倍
elif "高齢化" in map_metric:
    e_scale = 3000      # 値が数十オーダー（%）なので3000倍
else:
    e_scale = 1500

column_layer = pdk.Layer(
    "ColumnLayer",
    data=df,
    get_position=["lon", "lat"],         # 緯度経度
    get_elevation='safe_elev',           # 棒の高さとするカラム
    elevation_scale=e_scale,             # 上で定義した動的スケール
    radius=12000,                        # 棒の太さ
    get_fill_color="[safe_target > 0 ? 14 : 255, ...]", # 条件分岐による色指定
    pickable=True,
    auto_highlight=True,
)
"""
ARCH_EXP_5_TEXT = "教授が気になさる「日本地図上に3D棒グラフを綺麗に並べるPythonの書き方」のコアロジックです。`pydeck`（deck.glのPythonラッパー）を用いています。重要なのは、データの桁数に合わせて`elevation_scale`をif文で動的に切り替えている点です。このエンジニアリングの「一工夫」がないと、ある指標を選択した時は棒が宇宙まで伸び、別の指標の時は地面に埋もれて見えなくなってしまいます。"

ARCH_EXP_6_TITLE = "Step 6: Streamlitのフォームと状態管理"
ARCH_EXP_6_CODE = """
# st.form を用いて、スライダー変更ごとの即時リフレッシュ（画面のチラつき）を防止
with st.form("simulator_form"):
    sim_inputs = {}
    for feat in feature_cols:
        val = current_data[feat]
        min_val = float(df[feat].min())
        max_val = float(df[feat].max())
        
        # 辞書にスライダーの現在値を動的に格納
        sim_inputs[feat] = st.slider(f"{feat}", min_val, max_val, float(val))
        
    # このボタンが押された時のみ、form内のステートが確定し以降の処理が走る
    submitted = st.form_submit_button("AIで試算する")
"""
ARCH_EXP_6_TEXT = "Streamlitは通常、UI要素（スライダーなど）を動かすたびにPythonスクリプトを上から下まで再実行します。重いAIモデルを積んでいる場合、これはリフレッシュ地獄（PCのフリーズ）を招きます。これを防ぐため、`st.form`コンテキストマネージャー(`with`)を用いて、Submitボタンが押されるまで処理を保留させる設計にしています。"

ARCH_EXP_7_TITLE = "Step 7: デルタ加算（アンカリング）による推論補正"
ARCH_EXP_7_CODE = """
# ① 現在値のままモデルに入力したときのベース予測値
base_input_df = pd.DataFrame([current_data[feature_cols].to_dict()])
base_prediction = rf_model.predict(base_input_df)[0]

# ② スライダー変更後の予測値
input_df = pd.DataFrame([sim_inputs])
raw_prediction = rf_model.predict(input_df)[0]

# ③ モデルが予測した「変動幅（デルタ）」
diff = raw_prediction - base_prediction

# ④ 実際の現在値に変動幅を足して、最終的なシミュレーション結果とする
prediction = current_data[target_metric] + diff
"""
ARCH_EXP_7_TEXT = "Methodologyページでも解説した「デルタ加算方式」の実際のPython実装です。辞書型で受け取ったシミュレーション入力を`pd.DataFrame`化し、Scikit-learnの`.predict()`メソッドに渡しています。このたった数行のロジックが、システム全体のUXとシミュレーションの現実妥当性を担保しています。"

ARCH_EXP_8_TITLE = "Step 8: Plotlyを用いた動的レーダーチャート・オーバーレイ描画"
ARCH_EXP_8_CODE = """
fig_radar = go.Figure()

# シミュレーション後（変化がある場合のみハイライト表示）
if is_simulated:
    fig_radar.add_trace(go.Scatterpolar(
        r=radar_values_sim, 
        theta=radar_labels, 
        fill='toself', 
        name='シミュレーション後',
        line=dict(color='#f472b6', width=3, dash='dot'), 
        fillcolor='rgba(244, 114, 182, 0.2)'
    ))
    
# 選択県（現状）
fig_radar.add_trace(go.Scatterpolar(
    r=radar_values_base, 
    theta=radar_labels, 
    fill='toself' if not is_simulated else 'none', 
    name=f'{target_pref} (現状)',
    line=dict(color='#0ea5e9', width=3)
))

st.plotly_chart(fig_radar, use_container_width=True, theme=None)
"""
ARCH_EXP_8_TEXT = "Plotlyの`graph_objects`を用いて、レーダーチャートを「層（Trace）」として重ね塗りしています。シミュレーションが行われた場合（`is_simulated == True`）のみ、ピンク色のポリゴン（点線）を最背面に描画し、現状の青いポリゴンは透過処理（`fill='none'`）に切り替えることで、見事な「Before / After オーバーレイ」を実現しています。"
