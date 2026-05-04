from google.adk.tools.function_tool import FunctionTool

def generate_search_url(keyword: str, target: str = "google") -> str:
    """指定されたキーワードでGoogleまたは政府統計サイト(e-Stat)の検索URLを動的に生成します。
    
    Args:
        keyword: 検索キーワード（例: 交通事故 発生件数）
        target: 'google' または 'estat'
        
    Returns:
        検索URL
    """
    from urllib.parse import quote
    encoded_keyword = quote(keyword)
    
    if target.lower() == "google":
        return f"Google検索: https://www.google.com/search?q={encoded_keyword}"
    elif target.lower() == "estat":
        return f"e-Stat(政府統計)検索: https://www.e-stat.go.jp/stat-search?page=1&query={encoded_keyword}"
    else:
        return f"Google検索: https://www.google.com/search?q={encoded_keyword}"

# FunctionToolとして登録
generate_search_url_tool = FunctionTool(func=generate_search_url)
