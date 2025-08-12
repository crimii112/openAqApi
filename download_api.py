import os
from openaq import OpenAQ
from dotenv import load_dotenv
from pandas import json_normalize

load_dotenv()
api_key = os.getenv('OPENAQ_API_KEY')

def fetch_all_locations_in_country(client, iso="KR", limit=100):
    page = 1
    all_results = []
    while True:
        resp = client.locations.list(iso=iso, limit=limit, page=page)
        data = resp.dict()
        results = data.get('results', [])
        if not results:
            break
        all_results.extend(results)
        if len(results) < limit:
            break
        page += 1
    
    return all_results

with OpenAQ(api_key=api_key) as client:
    # 대한민국 측정소 전체 조회
    all_kr_locations = fetch_all_locations_in_country(client, iso="KR", limit=100)
    df_all = json_normalize(all_kr_locations)
    print(df_all[0:10])
    
    # 각 측정소별 최신 데이터 조회
    for location in all_kr_locations:
        locations_id = location['id']
        d = client.locations.latest(locations_id=locations_id).dict()
        print(json_normalize(d))
    