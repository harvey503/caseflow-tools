# -*- coding: utf-8 -*-
"""
Google Patents 中文专利查询工具。
利用 patents.google.com/xhr/query 接口，直接获取结构化的专利检索结果，绕过 JS 页面渲染。
"""

import sys
import argparse
import urllib.request
import urllib.parse
import json

def _ensure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError, TypeError):
            pass

def main():
    _ensure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Google Patents search tool.")
    parser.add_argument("--query", "-q", required=True, help="Search query string.")
    parser.add_argument("--country", "-c", default=None, help="Filter results by country code (e.g., CN).")
    
    args = parser.parse_args()
    
    q_param = f"q={args.query}"
    if args.country:
        q_param += f" country:{args.country}"
        
    encoded_q = urllib.parse.quote(q_param)
    url = f"https://patents.google.com/xhr/query?url={encoded_q}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read().decode('utf-8'))
            results = data.get('results', {})
            hits = results.get('cluster', [{}])[0].get('result', [])
            
            output_hits = []
            for hit in hits:
                patent = hit.get('patent', {})
                pub_num = patent.get('publication_number', '')
                
                # Double check country filter just in case
                if args.country and not pub_num.startswith(args.country):
                    continue
                    
                output_hits.append({
                    "pub_number": pub_num,
                    "title": patent.get('title', '').strip(),
                    "abstract": patent.get('snippet', '').strip(),
                    "publication_date": patent.get('publication_date', ''),
                    "assignee": patent.get('assignee', '').strip(),
                    "inventor": patent.get('inventor', '').strip()
                })
                
            print(json.dumps(output_hits, ensure_ascii=False, indent=2))
            return 0
    except Exception as e:
        print(f"Error querying Google Patents: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
