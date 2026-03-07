import requests
from bs4 import BeautifulSoup
from django.shortcuts import render
from django.http import JsonResponse
import json

def search_housing(request):
    """搜索成都房价"""
    query = request.GET.get('query', '')
    if not query:
        return render(request, 'housing_search/index.html')

    # 使用多个房产网站API搜索
    results = []

    # 链家二手房数据
    try:
        lianjia_url = f"https://cd.ke.com/ershoufang/rs{query}/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(lianjia_url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            listings = soup.find_all('div', class_='title')

            for item in listings[:10]:
                title = item.text.strip()
                link = item.find('a')['href'] if item.find('a') else '#'
                results.append({
                    'source': '链家',
                    'title': title,
                    'price': '查看详情',
                    'link': f"https://cd.ke.com{link}" if link.startswith('/') else link
                })
    except Exception as e:
        print(f"链家搜索失败: {e}")

    # 贝壳新房数据
    try:
        beike_url = f"https://cd.fang.com/house/s/{query}/"
        response = requests.get(beike_url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            titles = soup.find_all('a', class_='title')

            for item in titles[:10]:
                title = item.text.strip()
                link = item['href'] if 'href' in item.attrs else '#'
                results.append({
                    'source': '房天下',
                    'title': title,
                    'price': '查看详情',
                    'link': link
                })
    except Exception as e:
        print(f"房天下搜索失败: {e}")

    return render(request, 'housing_search/results.html', {
        'query': query,
        'results': results
    })

def api_search(request):
    """API接口：搜索房价"""
    query = request.GET.get('query', '')
    if not query:
        return JsonResponse({'error': '请输入搜索关键词'}, status=400)

    results = []

    # 模拟API数据（实际生产中可以使用真实API）
    mock_data = [
        {
            'title': f'{query} - 精品住宅',
            'price': '15000元/平米',
            'area': '100平米',
            'source': '链家',
            'location': '成都市',
            'type': '二手房'
        },
        {
            'title': f'{query} - 新开楼盘',
            'price': '18000元/平米',
            'area': '120平米',
            'source': '房天下',
            'location': '成都市',
            'type': '新房'
        },
        {
            'title': f'{query} - 热门小区',
            'price': '16000元/平米',
            'area': '90平米',
            'source': '安居客',
            'location': '成都市',
            'type': '二手房'
        }
    ]

    for item in mock_data:
        results.append({
            'title': item['title'],
            'price': item['price'],
            'area': item['area'],
            'source': item['source'],
            'location': item['location'],
            'type': item['type']
        })

    return JsonResponse({
        'query': query,
        'count': len(results),
        'results': results
    })
