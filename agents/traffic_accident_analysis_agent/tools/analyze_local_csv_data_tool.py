from google.adk.tools.function_tool import FunctionTool

def analyze_local_csv_data(filename: str = None, action: str = "list_files", target_column: str = None) -> str:
    """ローカルの ./data ディレクトリ内のCSVファイルを検索・読み込み、指定された分析を実行します。
    
    Args:
        filename: 分析するCSVファイルの名前やパス（例: '2020/honhyo_2020.csv'）。 action='list_files' の場合は不要です。
        action: 実行するアクション。'list_files'（ファイル一覧取得）, 'schema'（スキーマ情報）, 'head'（先頭5行）, 'summary'（基本統計量）, 'value_counts'（値の頻度）から選択。
        target_column: actionが 'value_counts' の場合などに指定する列名。
        
    Returns:
        分析結果の文字列
    """
    import pandas as pd
    import os
    import io
    import glob

    if action == "list_files":
        files = glob.glob('./data/**/*.csv', recursive=True) + glob.glob('./data/**/*.pdf', recursive=True) + glob.glob('./data/**/*.xlsx', recursive=True)
        if not files:
            return "エラー: ./data/ ディレクトリ内にファイルが見つかりません。"
        return "利用可能なファイル一覧:\n" + "\n".join(files)

    if not filename:
        return "エラー: action='list_files' 以外の場合、filename は必須です。"

    # Check if filename already includes 'data/', if not, prepend it.
    if filename.startswith('data/'):
        filepath = f"./{filename}"
    elif filename.startswith('./data/'):
        filepath = filename
    else:
        filepath = os.path.join("./data", filename)

    if not os.path.exists(filepath):
        return f"エラー: ファイル '{filepath}' が見つかりません。まずは action='list_files' で正確なパスを確認してください。"
    
    try:
        # エンコーディング対応（utf-8でダメならcp932などを試す）
        try:
            df = pd.read_csv(filepath)
        except UnicodeDecodeError:
            df = pd.read_csv(filepath, encoding='cp932', encoding_errors='replace')
        except Exception as e:
             return f"エラー: CSVの読み込みに失敗しました。詳細: {e}"
            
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
