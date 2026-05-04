from google.adk.tools.function_tool import FunctionTool

def analyze_local_data(file_name: str, operation: str = "schema") -> str:
    """ローカルの./dataディレクトリ内のファイルを読み込み、指定された操作を行います。
    
    Args:
        file_name: 読み込むファイル名（例: data.csv）
        operation: 'schema' (スキーマとデータ型の確認), 'head' (先頭5行の確認), 'summary' (要約統計量の確認) のいずれか
        
    Returns:
        分析結果の文字列
    """
    import os
    import pandas as pd
    
    file_path = os.path.join('./data', file_name)
    if not os.path.exists(file_path):
        return f"エラー: ファイル {file_path} が見つかりません。"
        
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            return f"エラー: サポートされていないファイル形式です ({file_name})"
            
        if operation == "schema":
            buffer = []
            buffer.append(f"ファイル: {file_name} のスキーマ情報:")
            buffer.append(f"行数: {df.shape[0]}, 列数: {df.shape[1]}")
            buffer.append("列とデータ型:")
            for col, dtype in df.dtypes.items():
                buffer.append(f"  - {col}: {dtype}")
            return "\n".join(buffer)
            
        elif operation == "head":
            return f"ファイル: {file_name} の先頭5行:\n{df.head().to_string()}"
            
        elif operation == "summary":
            return f"ファイル: {file_name} の要約統計量:\n{df.describe(include='all').to_string()}"
            
        else:
            return f"エラー: 不明な操作 '{operation}' です。'schema', 'head', 'summary' のいずれかを指定してください。"
            
    except Exception as e:
        return f"エラー: ファイルの読み込みまたは分析中に例外が発生しました: {str(e)}"

# FunctionToolとして登録
analyze_local_data_tool = FunctionTool(func=analyze_local_data)
