# ベースイメージとしてPython 3.11のスリム版を使用
FROM python:3.11-slim

# コンテナ内の作業ディレクトリを設定
WORKDIR /app

# 必要なパッケージ（OSレベル）をインストール
# ※ Streamlitやネットワーク通信で必要なものを追加
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# requirements.txtをコピーしてPythonパッケージをインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションのコードをコンテナ内にコピー
COPY . .

# Streamlitが使用するポートを公開
EXPOSE 8501

# ヘルスチェック用の設定（コンテナが正常に動いているか確認するため）
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# コンテナ起動時に実行されるコマンド（Streamlitアプリの起動）
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
