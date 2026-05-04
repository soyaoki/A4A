from google.adk.tools.function_tool import FunctionTool

def generate_search_urls(query: str) -> str:
    """指定したキーワードに関するGoogle検索および政府統計（e-Stat等）の検索URLを動的に生成します。
    分析に必要な外部情報や統計データを補完するために使用します。
    
    Args:
        query: 検索キーワード（例: '交通事故 発生件数 推移'）
        
    Returns:
        生成された検索URLのリストを含む文字列
    """
    from urllib.parse import quote
    
    encoded_query = quote(query)
    
    # Google検索URL
    google_url = f"https://www.google.com/search?q={encoded_query}"
    
    # e-Stat (政府統計の総合窓口) 検索URL
    estat_url = f"https://www.e-stat.go.jp/stat-search/files?page=1&query={encoded_query}"
    
    # 警察庁のサイト内検索URL (交通事故データ補完用)
    npa_url = f"https://www.google.com/search?q={encoded_query}+site:npa.go.jp"
    
    result = f"検索キーワード: '{query}'\n\n"
    result += f"1. Google 一般検索: {google_url}\n"
    result += f"2. e-Stat (政府統計の総合窓口): {estat_url}\n"
    result += f"3. 警察庁サイト内検索: {npa_url}\n"
    
    return result

# FunctionToolとして登録
generate_search_urls_tool = FunctionTool(func=generate_search_urls)
