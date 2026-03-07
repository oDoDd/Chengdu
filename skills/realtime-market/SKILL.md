---
name: realtime-market
description: Real-time market data and analysis for A-shares, Hong Kong stocks, US stocks, and commodity futures. Query real-time prices, changes, volume, K-line charts, and historical data. Send market alerts via Feishu bot for A-shares (600xxx/000xxx), HK stocks (0xxxx), US stocks (AAPL/TSLA), futures (GC/CL/SI), and indices. Use when user asks for stock quotes, market updates, price tracking, or investment research.
---

# Real-time Market Data

实时行情数据查询和分析，支持A股、港股、美股、商品期货的实时数据获取、分析和飞书机器人推送。

## 支持的市场

### 📈 股票市场
- **A股**：6开头(上海)、0开头(深圳)、3开头(创业板)
  - 示例：600519(茅台)、000001(平安银行)、300750(宁德时代)
- **港股**：5位数字代码
  - 示例：00700(腾讯)、00941(中国移动)
- **美股**：英文代码
  - 示例：AAPL(苹果)、TSLA(特斯拉)、MSFT(微软)

### 🌾 商品期货
- **国际期货**：GC(黄金)、CL(原油)、SI(白银)
- **国内期货**：主力合约代码
  - 示例：AU2406(黄金期货)、CU2406(铜期货)

### 📊 市场指数
- 上证指数：000001
- 深证成指：399001
- 创业板指：399006

## 快速开始

### 查询单个股票/期货

```bash
# A股
python3 scripts/market_data.py 600519

# 港股
python3 scripts/market_data.py 00700

# 美股
python3 scripts/market_data.py AAPL

# 商品期货
python3 scripts/market_data.py GC
```

### 获取K线数据

```bash
python3 -c "
import scripts.market_data as md
fetcher = md.MarketDataFetcher()
klines = fetcher.get_kline_data('600519', 'daily', 30)
for k in klines[:5]:
    print(f'{k[\"date\"]} 收:{k[\"close\"]} 高:{k[\"high\"]} 低:{k[\"low\"]}')
"
```

### 飞书机器人推送

设置环境变量后直接推送：

```bash
# 设置webhook地址
export FEISHU_MARKET_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/xxx"

# 推送行情到飞书
python3 scripts/feishu_market_push.py 600519
```

## API参考

### 核心类：MarketDataFetcher

主要行情数据获取类，提供以下方法：

#### get_stock_data(symbol)
获取股票实时数据

**参数：**
- `symbol`: 股票代码

**返回：**
```json
{
  "symbol": "600519",
  "name": "贵州茅台",
  "current": 1800.00,
  "change": 15.50,
  "change_percent": 0.87,
  "high": 1810.00,
  "low": 1785.00,
  "volume": 250000,
  "amount": 450000000000.0,
  "timestamp": "2026-03-05 14:30:00"
}
```

#### get_futures_data(symbol)
获取商品期货实时数据

**参数：**
- `symbol`: 期货代码（GC/CL/SI等）

**返回格式同股票数据**

#### get_index_data(index_code)
获取指数数据

**参数：**
- `index_code`: 指数代码（000001/399001/399006）

#### get_kline_data(symbol, period='daily', count=30)
获取K线数据

**参数：**
- `symbol`: 标的代码
- `period`: 'daily'(日线)/'weekly'(周线)/'monthly'(月线)
- `count`: 获取数据条数

**返回：**
```json
[
  {
    "date": "2026-03-01",
    "open": 1790.00,
    "close": 1800.00,
    "high": 1810.00,
    "low": 1785.00,
    "volume": 250000
  }
]
```

### 飞书推送类：FeishuMarketPusher

向飞书机器人发送行情数据

#### send_text(content)
发送文本消息

#### send_card(title, content, elements=None)
发送卡片消息

#### send_market_card(market_data)
发送格式化的行情卡片

## 数据源

### 免费API（已集成）
1. **新浪财经API** - 主数据源
   - 股票实时行情
   - 指数数据
   - 国内期货数据

2. **东方财富API** - K线数据
   - 日K、周K、月K
   - 历史数据

3. **Yahoo Finance** - 国际期货
   - 黄金、原油、白银
   - 美股实时数据

## 使用场景

### 1. 日常行情查询
用户询问股票价格时，直接调用脚本获取最新数据并展示。

### 2. 投资研究
获取历史K线数据，分析走势，帮助用户做出投资决策。

### 3. 飞书推送集成
结合定时任务，定期推送自选股行情到飞书群或个人。

### 4. 风险监控
设置涨跌幅监控，达到阈值时发送预警。

## 飞书机器人配置

### 创建机器人

1. 在飞书开放平台创建应用
2. 开启机器人能力
3. 获取webhook地址

### 推送行情

```python
import sys
sys.path.append('scripts')
from market_data import MarketDataFetcher
from feishu_market_push import FeishuMarketPusher

fetcher = MarketDataFetcher()
pusher = FeishuMarketPusher()

# 获取并推送茅台行情
data = fetcher.get_stock_data('600519')
pusher.send_market_card(data)
```

## 常见问题

### Q: 为什么获取不到美股数据？
A: 美股数据使用Yahoo Finance，可能需要代理。优先使用新浪财经的港股和A股数据。

### Q: K线数据不准确？
A: K线数据来自东方财富，不同数据源可能有细微差异。建议对比多个数据源。

### Q: 如何添加更多市场？
A: 在MarketDataFetcher类中添加新的API接口和数据解析逻辑。

### Q: 飞书推送失败？
A: 检查webhook地址是否正确，确保机器人有发送消息权限。

## 批量查询示例

```bash
# 查询多只股票
for stock in 600519 000001 00700 AAPL; do
    python3 scripts/market_data.py $stock
    echo "---"
done
```

## 图表可视化

K线数据可以用于生成图表：

```python
import matplotlib.pyplot as plt
import scripts.market_data as md

fetcher = md.MarketDataFetcher()
klines = fetcher.get_kline_data('600519', 'daily', 30)

dates = [k['date'] for k in klines]
closes = [k['close'] for k in klines]

plt.figure(figsize=(12, 6))
plt.plot(dates, closes)
plt.title('贵州茅台 K线')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('kline_chart.png')
```

## 数据字段说明

### 股票数据字段
- `symbol`: 股票代码
- `name`: 股票名称
- `current`: 当前价格
- `change`: 涨跌额
- `change_percent`: 涨跌幅(%)
- `high`: 今日最高
- `low`: 今日最低
- `volume`: 成交量
- `amount`: 成交额

### 期货数据字段
与股票相同，但价格单位可能不同（美元/人民币）