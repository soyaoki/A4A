from google.adk.tools.function_tool import FunctionTool

def analyze_local_csv_data(filename: str, action: str = "schema", target_column: str = None) -> str:
    """ローカルの ./data ディレクトリ内のCSVファイルを読み込み、指定された分析を実行します。
    
    Args:
        filename: 分析するCSVファイルの名前（例: 'accidents.csv'）。./data/ 以下のファイルが対象です。
        action: 実行するアクション。'schema'（スキーマ情報）, 'head'（先頭5行）, 'summary'（基本統計量）, 'value_counts'（値の頻度）から選択。
        target_column: actionが 'value_counts' の場合などに指定する列名。
        
    Returns:
        分析結果の文字列
    """
    import pandas as pd
    import os
    import io

    filepath = os.path.join("./data", filename)
    if not os.path.exists(filepath):
        return f"エラー: ファイル '{filepath}' が見つかりません。"
    
    try:
        # エンコーディング対応（utf-8でダメならcp932などを試す）
        try:
            df = pd.read_csv(filepath)
        except UnicodeDecodeError:
            df = pd.read_csv(filepath, encoding='cp932')
            
        if action == "schema":
            buffer = io.StringIO()
            df.info(buf=buffer)
            return f"データスキーマ情報:\n{buffer.getvalue()}"
            
        elif action == "head":
            return f"先頭5行のデータ:\n{df.head().to_string()}"
            
        elif action == "summary":
            return f"基本統計量:\n{df.describe(include='all').to_string()}"
            
        elif action == "value_counts":
            if not target_column:
                return "エラー: action='value_counts' の場合、target_column を指定してください。"
            if target_column not in df.columns:
                return f"エラー: 列 '{target_column}' がデータ内に存在しません。"
            return f"'{target_column}' の値の頻度:\n{df[target_column].value_counts().to_string()}"
            
        else:
            return f"エラー: 未知のアクション '{action}' です。"
            
    except Exception as e:
        return f"データの読み込みまたは分析中にエラーが発生しました: {str(e)}"

# FunctionToolとして登録
analyze_local_csv_data_tool = FunctionTool(func=analyze_local_csv_data)
