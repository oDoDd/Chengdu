#!/usr/bin/env python3
"""
飞书机器人行情推送脚本
用于向飞书发送实时行情数据
"""

import requests
import json
import sys
import os

class FeishuMarketPusher:
    """飞书行情推送器"""
    
    def __init__(self, webhook_url=None):
        """
        初始化推送器
        webhook_url: 飞书机器人webhook地址
        """
        self.webhook_url = webhook_url or os.environ.get('FEISHU_MARKET_WEBHOOK', '')
        self.headers = {
            'Content-Type': 'application/json'
        }
    
    def send_text(self, content):
        """发送文本消息"""
        if not self.webhook_url:
            print("⚠️ 未配置飞书webhook地址")
            return False
        
        try:
            data = {
                "msg_type": "text",
                "content": {
                    "text": content
                }
            }
            
            response = requests.post(self.webhook_url, headers=self.headers, json=data)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('code') == 0:
                    print("✅ 飞书消息发送成功")
                    return True
                else:
                    print(f"❌ 飞书发送失败: {result.get('msg', '未知错误')}")
                    return False
            else:
                print(f"❌ 飞书API请求失败: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ 飞书推送异常: {str(e)}")
            return False
    
    def send_card(self, title, content, elements=None):
        """发送卡片消息"""
        if not self.webhook_url:
            print("⚠️ 未配置飞书webhook地址")
            return False
        
        try:
            card_content = {
                "config": {
                    "wide_screen_mode": True
                },
                "header": {
                    "title": {
                        "content": title,
                        "tag": "plain_text"
                    }
                },
                "elements": []
            }
            
            # 添加主要内容
            card_content["elements"].append({
                "tag": "div",
                "text": {
                    "content": content,
                    "tag": "lark_md"
                }
            })
            
            # 添加额外元素
            if elements:
                for element in elements:
                    card_content["elements"].append(element)
            
            data = {
                "msg_type": "interactive",
                "card": card_content
            }
            
            response = requests.post(self.webhook_url, headers=self.headers, json=data)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('code') == 0:
                    print("✅ 飞书卡片发送成功")
                    return True
                else:
                    print(f"❌ 飞书发送失败: {result.get('msg', '未知错误')}")
                    return False
            else:
                print(f"❌ 飞书API请求失败: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ 飞书推送异常: {str(e)}")
            return False
    
    def send_market_card(self, market_data):
        """发送行情卡片"""
        if not market_data or market_data.get('error'):
            return self.send_text("❌ 无法获取市场数据")
        
        symbol = market_data['symbol']
        name = market_data['name']
        current = market_data['price'] if market_data.get('price') else market_data['current']
        change = market_data['change']
        change_percent = market_data['change_percent']
        
        # 判断涨跌颜色
        if change > 0:
            trend = "📈 上涨"
            color = "green"
        elif change < 0:
            trend = "📉 下跌"
            color = "red"
        else:
            trend = "➡️ 平盘"
            color = "gray"
        
        # 格式化涨跌幅
        change_str = f"+{change:+.2f} ({change_percent:+.2f}%)" if change != 0 else "0.00 (0.00%)"
        
        title = f"{name} ({symbol}) 实时行情"
        content = f"""
**💰 当前价格**: {current:.2f}
**📊 涨跌幅**: {change_str} {trend}

**📈 今日最高**: {market_data['high']:.2f}
**📉 今日最低**: {market_data['low']:.2f}
**📦 成交量**: {market_data['volume']:,}
**💵 成交额**: {market_data['amount']/100000000:.2f}亿

**⏰ 更新时间**: {market_data.get('timestamp', '')}
"""
        
        # 添加操作按钮
        elements = [
            {
                "tag": "action",
                "actions": [
                    {
                        "tag": "button",
                        "text": {
                            "content": "查看K线",
                            "tag": "plain_text"
                        },
                        "type": "primary",
                        "value": f"kline_{symbol}"
                    },
                    {
                        "tag": "button",
                        "text": {
                            "content": "历史数据",
                            "tag": "plain_text"
                        },
                        "type": "default",
                        "value": f"history_{symbol}"
                    }
                ]
            }
        ]
        
        return self.send_card(title, content, elements)

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("使用方法: python3 feishu_market_push.py <股票代码>")
        print("示例: python3 feishu_market_push.py 600519")
        sys.exit(1)
    
    # 导入行情获取器
    import market_data
    
    fetcher = market_data.MarketDataFetcher()
    pusher = FeishuMarketPusher()
    
    symbol = sys.argv[1]
    
    # 获取行情数据
    data = fetcher.get_stock_data(symbol)
    if not data:
        data = fetcher.get_futures_data(symbol)
    
    # 推送到飞书
    if data:
        pusher.send_market_card(data)
    else:
        pusher.send_text(f"❌ 无法获取 {symbol} 的行情数据")

if __name__ == "__main__":
    main()