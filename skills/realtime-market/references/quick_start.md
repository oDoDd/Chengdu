# Real-time Market Skill - 快速开始指南

## 基本使用

### 1. 查询股票行情

```bash
cd /home/adm29968/.openclaw/workspace/skills/realtime-market

# A股示例
python3 scripts/market_data.py 600519  # 贵州茅台
python3 scripts/market_data.py 000001  # 平安银行

# 港股示例
python3 scripts/market_data.py 00700  # 腾讯控股
python3 scripts/market_data.py 00941  # 中国移动

# 美股示例
python3 scripts/market_data.py AAPL  # 苹果公司
python3 scripts/market_data.py TSLA  # 特斯拉
```

### 2. 查询商品期货

```bash
# 国际期货
python3 scripts/market_data.py GC  # 黄金期货
python3 scripts/market_data.py CL  # 原油期货
python3 scripts/market_data.py SI  # 白银期货
```

### 3. 获取K线数据

```python
import sys
sys.path.append('scripts')
from market_data import MarketDataFetcher

fetcher = MarketDataFetcher()

# 获取茅台30天日K线
klines = fetcher.get_kline_data('600519', 'daily', 30)

# 打印最近5天数据
for k in klines[:5]:
    print(f"{k['date']} 开:{k['open']} 收:{k['close']} 高:{k['high']} 低:{k['low']}")
```

## 飞书机器人推送

### 1. 配置Webhook

```bash
# 设置环境变量
export FEISHU_MARKET_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxxxxxxxxxx"
```

### 2. 推送行情到飞书

```bash
# 推送单只股票
python3 scripts/feishu_market_push.py 600519
```

### 3. 批量推送

```bash
# 推送多只股票
for stock in 600519 000001 00700; do
    python3 scripts/feishu_market_push.py $stock
    sleep 1
done
```

## 定时推送设置

### 每天收盘后推送

```bash
# 添加到crontab
crontab -e

# 每天15:00推送（A股收盘时间）
0 15 * * 1-5 /home/adm29968/.openclaw/workspace/skills/realtime-market/scripts/feishu_market_push.py 600519 >> /tmp/market_push.log 2>&1
```

### 每小时推送一次

```bash
# 每小时推送
0 * * * 1-5 /home/adm29968/.openclaw/workspace/skills/realtime-market/scripts/feishu_market_push.py 600519 >> /tmp/market_push.log 2>&1
```

## Python脚本集成

### 在其他脚本中使用

```python
#!/usr/bin/env python3
import sys
sys.path.append('/path/to/realtime-market/scripts')
from market_data import MarketDataFetcher
from feishu_market_push import FeishuMarketPusher

# 创建获取器和推送器
fetcher = MarketDataFetcher()
pusher = FeishuMarketPusher()

# 获取多只股票数据
stocks = ['600519', '000001', '00700']
for stock in stocks:
    data = fetcher.get_stock_data(stock)
    if data:
        pusher.send_market_card(data)
        print(f"已推送: {data['name']}")
```

## 自定义功能扩展

### 添加新的数据源

在 `MarketDataFetcher` 类中添加新方法：

```python
def get_custom_api(self, symbol):
    """自定义数据源"""
    url = f"https://your-api.com/stock/{symbol}"
    response = requests.get(url)
    # 解析数据并返回标准格式
    return self.parse_custom_data(response.json())
```

### 自定义飞书消息格式

修改 `FeishuMarketPusher` 类中的消息模板：

```python
def send_custom_card(self, data):
    """自定义卡片格式"""
    title = f"{data['name']} 行情"
    content = f"""
**价格**: {data['current']}
**涨跌**: {data['change_percent']%
"""
    return self.send_card(title, content)
```

## 故障排查

### 问题：无法获取数据
**解决方案**：
1. 检查网络连接
2. 查看API是否被限制
3. 尝试不同的数据源

### 问题：飞书推送失败
**解决方案**：
1. 检查webhook地址是否正确
2. 确认机器人权限设置
3. 查看错误日志

### 问题：K线数据不准
**解决方案**：
1. 不同数据源可能有差异
2. 建议对比多个数据源
3. 检查数据时间范围

## 性能优化

### 批量查询优化

```python
# 使用多线程加速批量查询
from concurrent.futures import ThreadPoolExecutor

def fetch_stock(stock):
    return fetcher.get_stock_data(stock)

stocks = ['600519', '000001', '00700']
with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(fetch_stock, stocks))
```

### 缓存数据

```python
# 添加缓存避免重复请求
from functools import lru_cache

@lru_cache(maxsize=100)
def get_stock_with_cache(symbol):
    return fetcher.get_stock_data(symbol)
```

## 数据格式说明

### 返回数据字段

```json
{
  "symbol": "600519",        // 股票代码
  "name": "贵州茅台",        // 股票名称
  "current": 1800.00,        // 当前价格
  "change": 15.50,            // 涨跌额
  "change_percent": 0.87,      // 涨跌幅
  "high": 1810.00,           // 最高价
  "low": 1785.00,            // 最低价
  "volume": 250000,          // 成交量
  "amount": 450000000000,    // 成交额
  "timestamp": "2026-03-05 14:30:00"  // 更新时间
}
```

## 更多示例

### 监控涨跌幅

```python
def monitor_stocks(stocks, threshold=5.0):
    """监控涨跌幅"""
    alerts = []
    for stock in stocks:
        data = fetcher.get_stock_data(stock)
        if abs(data['change_percent']) >= threshold:
            alerts.append(f"{data['name']} 涨跌{data['change_percent']:.2f}%")
    return alerts
```

### 生成价格报告

```python
def generate_report(stocks):
    """生成价格报告"""
    report = "📊 市场行情报告\n\n"
    for stock in stocks:
        data = fetcher.get_stock_data(stock)
        emoji = "📈" if data['change'] > 0 else "📉"
        report += f"{emoji} {data['name']}: {data['current']} ({data['change_percent']:+.2f}%)\n"
    return report
```