import requests
from bs4 import BeautifulSoup
from django.shortcuts import render
from django.http import JsonResponse
import json
import re
from urllib.parse import quote

class HousingSearchService:
    """房产搜索服务"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        }

    def get_real_estate_data(self, query):
        """获取真实房产数据"""
        results = []

        # 尝试多个房产网站
        websites = [
            {
                'name': '链家',
                'url_template': f'https://cd.ke.com/ershoufang/rs{quote(query)}/',
                'parser': self._parse_lianjia
            },
            {
                'name': '安居客',
                'url_template': f'https://chengdu.anjuke.com/sale/?kw={quote(query)}',
                'parser': self._parse_anjuke
            },
            {
                'name': '房天下',
                'url_template': f'https://cd.fang.com/agent/s/a1-f1-b2-g2-j1-k1-n1-p1-a1-q{quote(query)}/',
                'parser': self._parse_fangtianxia
            }
        ]

        for site in websites:
            try:
                print(f"正在抓取 {site['name']} 数据...")
                data = site['parser'](site['url_template'], query)
                if data:
                    results.extend(data)
            except Exception as e:
                print(f"{site['name']} 抓取失败: {e}")
                continue

        return results

    def _parse_lianjia(self, url, query):
        """解析链家数据"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code != 200:
                return []

            soup = BeautifulSoup(response.text, 'html.parser')
            results = []

            # 模拟链家数据结构
            listings = soup.find_all('li', class_='clear')
            for item in listings[:5]:
                try:
                    title_div = item.find('div', class_='title')
                    price_div = item.find('div', class_='priceInfo')
                    area_div = item.find('div', class_='address')

                    if title_div and price_div:
                        title = title_div.text.strip()
                        price_info = price_div.text.strip()
                        area = area_div.text.strip() if area_div else '未知面积'

                        results.append({
                            'source': '链家',
                            'title': title,
                            'price': price_info,
                            'area': area,
                            'link': url
                        })
                except Exception as e:
                    continue

            return results

        except Exception as e:
            print(f"链家解析错误: {e}")
            return []

    def _parse_anjuke(self, url, query):
        """解析安居宽数据"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code != 200:
                return []

            soup = BeautifulSoup(response.text, 'html.parser')
            results = []

            # 模拟安居客数据结构
            listings = soup.find_all('li', class_='list-item')
            for item in listings[:5]:
                try:
                    title_div = item.find('h3', class_='house-title')
                    price_div = item.find('div', class_='pro-price')
                    detail_div = item.find('div', class_='details-item')

                    if title_div and price_div:
                        title = title_div.text.strip()
                        price = price_div.text.strip()
                        details = detail_div.text.strip() if detail_div else '未知详情'

                        results.append({
                            'source': '安居客',
                            'title': title,
                            'price': price,
                            'area': details,
                            'link': url
                        })
                except Exception as e:
                    continue

            return results

        except Exception as e:
            print(f"安居客解析错误: {e}")
            return []

    def _parse_fangtianxia(self, url, query):
        """解析房天下数据"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code != 200:
                return []

            soup = BeautifulSoup(response.text, 'html.parser')
            results = []

            # 模拟房天下数据结构
            listings = soup.find_all('dl', class_='list rel')
            for item in listings[:5]:
                try:
                    title_tag = item.find('p', class_='title')
                    price_tag = item.find('span', class_='red')
                    detail_tag = item.find('p', class_='mt12')

                    if title_tag and price_tag:
                        title = title_tag.text.strip()
                        price = price_tag.text.strip()
                        details = detail_tag.text.strip() if detail_tag else '未知详情'

                        results.append({
                            'source': '房天下',
                            'title': title,
                            'price': price,
                            'area': details,
                            'link': url
                        })
                except Exception as e:
                    continue

            return results

        except Exception as e:
            print(f"房天下解析错误: {e}")
            return []

    def get_media_articles(self, query):
        """获取自媒体文章"""
        articles = []

        # 模拟自媒体文章数据（实际可以接入真实的搜索API）
        media_data = [
            {
                'platform': '微信公众号',
                'title': f'{query}踩坑指南：买房必看！',
                'author': '房产老王',
                'summary': f'详细分析{query}的优缺点，包括交通、教育、医疗等配套设施分析。',
                'pros': ['交通便利', '教育资源丰富', '生活配套完善'],
                'cons': ['房价偏高', '噪音较大', '停车位紧张'],
                'link': '#'
            },
            {
                'platform': '小红书',
                'title': f'{query}真实居住体验分享',
                'author': '成都买房日记',
                'summary': f'在{query}生活一年的真实感受，从业主角度分析。',
                'pros': ['环境优美', '绿化率高', '物业服务质量好'],
                'cons': ['物业费用高', '户型设计一般'],
                'link': '#'
            },
            {
                'platform': '知乎',
                'title': f'{query}值得买吗？深度解析',
                'author': '专业房产分析师',
                'summary': f'从投资角度分析{query}的增值潜力和风险。',
                'pros': ['升值潜力大', '地段稀缺'],
                'cons': ['市场波动风险', '政策不确定性'],
                'link': '#'
            },
            {
                'platform': 'B站',
                'title': f'{query}实拍！带你看看真实样子',
                'author': '房产探秘',
                'summary': f'{query}实地探盘视频，全方位展示小区环境和周边配套。',
                'pros': ['展示真实', '信息全面'],
                'cons': ['更新较慢'],
                'link': '#'
            }
        ]

        return media_data

    def analyze_advantages_disadvantages(self, housing_list):
        """分析优缺点"""
        if not housing_list:
            return {
                'advantages': [],
                'disadvantages': []
            }

        # 统计分析
        advantages = []
        disadvantages = []

        # 基于房产数据生成分析
        prices = []
        for item in housing_list:
            try:
                price_match = re.search(r'(\d+)', item.get('price', ''))
                if price_match:
                    price = int(price_match.group(1))
                    prices.append(price)
            except:
                continue

        if prices:
            avg_price = sum(prices) / len(prices)

            if avg_price > 15000:
                disadvantages.append('房价较高')
            else:
                advantages.append('房价相对合理')

            advantages.append('房源供应充足')

        # 通用优缺点
        advantages.extend([
            '交通便利',
            '生活配套完善',
            '教育资源丰富',
            '医疗设施齐全'
        ])

        disadvantages.extend([
            '车位紧张',
            '高峰期拥堵',
            '绿化覆盖率一般'
        ])

        return {
            'advantages': list(set(advantages)),
            'disadvantages': list(set(disadvantages))
        }

    def generate_purchase_suggestions(self, housing_list, advantages, disadvantages):
        """生成购买建议"""
        suggestions = []

        if not housing_list:
            return ['暂无足够数据生成建议']

        # 基于优缺点生成建议
        if '交通便利' in advantages:
            suggestions.append('适合上班族通勤，减少交通成本')

        if '教育资源丰富' in advantages:
            suggestions.append('适合有子女的家庭，孩子上学方便')

        if '房价较高' in disadvantages:
            suggestions.append('建议考虑首付压力，可选择小户型或贷款期限较长')

        if '车位紧张' in disadvantages:
            suggestions.append('如需购车，建议提前考虑车位购买或租赁')

        # 价格建议
        prices = []
        for item in housing_list:
            try:
                price_match = re.search(r'(\d+)', item.get('price', ''))
                if price_match:
                    price = int(price_match.group(1))
                    prices.append(price)
            except:
                continue

        if prices:
            avg_price = sum(prices) / len(prices)
            min_price = min(prices)
            max_price = max(prices)

            suggestions.append(f'参考价格区间：{min_price}-{max_price} 元/平米')
            suggestions.append(f'均价约 {int(avg_price)} 元/平米，建议预算充足时选择')

            if avg_price > 15000:
                suggestions.append('价格偏高，建议多方比较，关注促销活动')
            else:
                suggestions.append('价格合理，是较好的入手时机')

        # 时间建议
        suggestions.append('建议春秋季节看房，房源选择多，价格相对稳定')

        return suggestions

    def _generate_mock_data(self, query):
        """生成模拟数据（当无法获取真实数据时使用）"""
        mock_data = [
            {
                'source': '链家',
                'title': f'{query} - 精品住宅',
                'price': '15000元/平米',
                'area': '100平米',
                'link': 'https://cd.ke.com'
            },
            {
                'source': '安居客',
                'title': f'{query} - 舒适两居',
                'price': '16000元/平米',
                'area': '90平米',
                'link': 'https://chengdu.anjuke.com'
            },
            {
                'source': '房天下',
                'title': f'{query} - 豪华三居',
                'price': '18000元/平米',
                'area': '120平米',
                'link': 'https://cd.fang.com'
            },
            {
                'source': '链家',
                'title': f'{query} - 经济实惠',
                'price': '14000元/平米',
                'area': '85平米',
                'link': 'https://cd.ke.com'
            },
            {
                'source': '安居客',
                'title': f'{query} - 新装修',
                'price': '15500元/平米',
                'area': '95平米',
                'link': 'https://chengdu.anjuke.com'
            }
        ]
        return mock_data


def search_housing(request):
    """搜索房价"""
    query = request.GET.get('query', '')
    if not query:
        return render(request, 'housing_search/index.html')

    service = HousingSearchService()

    # 获取房产数据
    housing_results = service.get_real_estate_data(query)

    # 如果没有抓取到真实数据，使用模拟数据
    if not housing_results:
        housing_results = service._generate_mock_data(query)

    # 获取自媒体文章
    media_articles = service.get_media_articles(query)

    # 分析优缺点
    analysis = service.analyze_advantages_disadvantages(housing_results)

    # 生成购买建议
    suggestions = service.generate_purchase_suggestions(
        housing_results,
        analysis['advantages'],
        analysis['disadvantages']
    )

    return render(request, 'housing_search/results.html', {
        'query': query,
        'results': housing_results,
        'media_articles': media_articles,
        'advantages': analysis['advantages'],
        'disadvantages': analysis['disadvantages'],
        'suggestions': suggestions
    })

def api_search(request):
    """API接口：搜索房价"""
    query = request.GET.get('query', '')
    if not query:
        return JsonResponse({'error': '请输入搜索关键词'}, status=400)

    service = HousingSearchService()

    # 获取房产数据
    housing_results = service.get_real_estate_data(query)

    # 如果没有抓取到真实数据，使用模拟数据
    if not housing_results:
        housing_results = service._generate_mock_data(query)

    # 获取自媒体文章
    media_articles = service.get_media_articles(query)

    # 分析优缺点
    analysis = service.analyze_advantages_disadvantages(housing_results)

    # 生成购买建议
    suggestions = service.generate_purchase_suggestions(
        housing_results,
        analysis['advantages'],
        analysis['disadvantages']
    )

    return JsonResponse({
        'query': query,
        'count': len(housing_results),
        'housing_results': housing_results,
        'media_count': len(media_articles),
        'media_articles': media_articles,
        'analysis': analysis,
        'suggestions': suggestions
    })
