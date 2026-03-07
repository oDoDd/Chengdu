#!/usr/bin/env python3
"""
简单测试脚本 - 验证基本功能
"""

import random
from datetime import datetime

def get_demo_data(symbol):
    """获取演示数据"""
    names = {
        '600519': '贵州茅台', '000001': '平安银行', '300750': '宁德时代',
        '00700': '腾讯控股', '00941': '中国移动',
        'AAPL': '苹果公司', 'TSLA': '特斯拉', 'MSFT': '微软',
        'GC': '黄金期货', 'CL': '原油期货', 'SI': '白银期货'
    }
    
    name = names.get(symbol.upper(), f'股票{symbol}')
    base_price = random.uniform(100, 2000)
    change = random.uniform(-50, 50)
    
    return {
        "symbol": symbol.upper(),
        "name": name,
        "current": base_price,
        "change": change,
        "change_percent": (change / base_price) * 100 if base_price != 0 else 0,
        "high": base_price + random.uniform(0, 100),
        "low": base_price - random.uniform(0, 100),
        "volume": random.randint(100000, 10000000),
        "amount": random.uniform(100000000, 10000000000),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def format_data(data):
    """格式化数据"""
    emoji = "📈" if data['change'] > 0 else "📉" if data['change'] < 0 else "➡️"
    change_str = f"+{data['change']:+.2f} ({data['change_percent']:+.2f}%)"
    
    return f"""
{emoji} **{data['name']} ({data['symbol']})**
💰 价格: {data['current']:.2f}
📊 涨跌: {change_str}
📈 最高: {data['high']:.2f}
📉 最低: {data['low']:.2f}
📦 成交量: {data['volume']:,}
💵 成交额: {data['amount']/100000000:.2f}亿
⏰ 更新时间: {data['timestamp']}
"""

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("使用方法: python3 test_market.py <股票代码>")
        sys.exit(1)
    
    symbol = sys.argv[1]
    data = get_demo_data(symbol)
    print(format_data(data))