import pandas as pd
import numpy as np

def integrate_and_clean_data(macro_df: pd.DataFrame, micro_df: pd.DataFrame) -> pd.DataFrame:
    """
    マクロデータ(e-Stat)とミクロデータ(厚労省)を結合し、
    分析しやすいようにデータのクリーニング（欠損値処理など）を行います。
    
    引数:
        macro_df (pd.DataFrame): e-Statから取得したマクロデータ
        micro_df (pd.DataFrame): 厚労省等から取得した病院データ
        
    戻り値:
        pd.DataFrame: 結合・クレンジング済みのデータ
    """
    # 1. データの結合 (JOIN)
    # '都道府県' 列をキーにして、2つのDataFrameを結合します。
    # on='都道府県': 結合のキーとなる列を指定
    # how='inner': 両方のデータに存在する都道府県のみを残す（内部結合）
    merged_df = pd.merge(macro_df, micro_df, on='都道府県', how='inner')
    
    # 2. データのクレンジング (ETL: 欠損値の処理)
    # ゼミ生向けポイント: 現実のデータには必ず「欠落（欠損値）」があります。これをどう扱うかが重要です。
    
    # 今回は、財務指標（利益率、病床利用率）に欠損値がある場合、全体の「平均値」で埋める処理を行います。
    # mean() 関数で平均値を計算し、fillna() 関数で欠損値(NaN)をその値で置き換えます。
    
    if '平均医業利益率(%)' in merged_df.columns:
        mean_profit = merged_df['平均医業利益率(%)'].mean()
        # inplace=False（デフォルト）なので、結果を再度列に代入します
        merged_df['平均医業利益率(%)'] = merged_df['平均医業利益率(%)'].fillna(mean_profit)
        
    if '平均病床利用率(%)' in merged_df.columns:
        mean_occupancy = merged_df['平均病床利用率(%)'].mean()
        merged_df['平均病床利用率(%)'] = merged_df['平均病床利用率(%)'].fillna(mean_occupancy)
    
    # 3. 新しい指標の作成
    # 既存の列を使って、分析用の新しい列（特徴量）を作ることができます。
    # 例: 1病院あたりの一般病床数
    if '一般病床数' in merged_df.columns and '病院数' in merged_df.columns:
        merged_df['1病院あたり病床数'] = merged_df['一般病床数'] / merged_df['病院数']
        # 見やすいように小数点以下1桁に丸める
        merged_df['1病院あたり病床数'] = merged_df['1病院あたり病床数'].round(1)

    return merged_df

# テスト用
if __name__ == "__main__":
    from data_fetcher import fetch_estat_data, scrape_mhlw_hospital_data
    
    df1 = fetch_estat_data()
    df2 = scrape_mhlw_hospital_data()
    
    final_df = integrate_and_clean_data(df1, df2)
    print("--- 結合・クレンジング後のデータ ---")
    print(final_df.head(15)) # 欠損値を持たせたデータが平均で埋まっているか確認できる
