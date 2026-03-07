# 飞书应用配置信息

## 应用凭证
- **App ID**: cli_a92c579ef5a11bc2
- **App Secret**: 9MCq9uAJk60y1Q9fW6rvVeu8vFvaoxHC

## 配置状态
✅ 应用信息已提供
⏳ 需要获取 Webhook 地址

## 下一步

### 选项1：使用 API 获取 Webhook

可以使用飞书开放平台 API 获取 webhook：

```bash
curl -X POST https://open.feishu.cn/open-apis/bot/v2/hook/get \
  -H "Content-Type: application/json" \
  -d '{
    "app_id": "cli_a92c579ef5a11bc2",
    "app_secret": "9MCq9uAJk60y1Q9fW6rvVeu8vFvaoxHC"
  }'
```

### 选项2：在飞书开放平台手动获取

1. 登录 [飞书开放平台](https://open.feishu.cn/)
2. 进入你的应用（App ID: cli_a92c579ef5a11bc2）
3. 找到"事件与回调"或"机器人管理"
4. 获取 Webhook 地址

### 选项3：临时使用测试地址（仅用于测试）

可以使用飞书提供的测试 webhook 地址进行功能测试，实际推送需要正式地址。

## 配置后

获取到 Webhook 地址后，运行：

```bash
cd /home/adm29968/.openclaw/workspace/skills/realtime-market

# 设置 webhook
export FEISHU_MARKET_WEBHOOK="你的webhook地址"

# 测试推送
python3 scripts/feishu_market_push.py 600519
```

---

**注意**：这个配置是用于飞书机器人推送行情，不是小红书登录。