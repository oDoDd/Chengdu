# 飞书 Webhook 配置指南

## 步骤1：登录飞书开放平台

1. 访问 [飞书开放平台](https://open.feishu.cn/)
2. 使用你的飞书账号登录

## 步骤2：创建应用

1. 点击 **"创建企业自建应用"**
2. 填写应用信息：
   - **应用名称**：例如 "行情机器人"
   - **应用描述**：例如 "实时行情推送机器人"
   - **应用图标**：上传一个图标
3. 点击 **"创建"**

## 步骤3：添加机器人能力

1. 进入刚创建的应用
2. 在左侧菜单选择 **"权限管理"**
3. 搜索并添加以下权限：
   - `im:message` - 发送消息
   - `im:message:send_as_bot` - 以机器人身份发送
4. 点击 **"申请权限"**

## 步骤4：获取 App ID 和 App Secret

1. 在左侧菜单选择 **"凭证与基础信息"**
2. 复制以下信息：
   - **App ID**（格式：cli_xxxxxxxx）
   - **App Secret**（格式：xxxxxxxxxxxxx）

## 步骤5：获取 Webhook 地址

有两种方式获取 webhook：

### 方式1：通过飞书开放平台（推荐）

1. 在左侧菜单选择 **"事件与回调"**
2. 点击 **"添加回调"**
3. 选择 **"通过机器人推送消息"**
4. 复制生成的 **Webhook URL**
   - 格式：`https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxxxxxxxxxx`

### 方式2：通过 API 获取（更灵活）

1. 在左侧菜单选择 **"API 使用指南"**
2. 找到 **"获取自定义机器人 webhook"**
3. 或者直接使用 API 调用：
   ```
   POST https://open.feishu.cn/open-apis/bot/v2/hook/get
   ```
4. 需要提供：
   - app_id: 你的 App ID
   - app_secret: 你的 App Secret

## 步骤6：配置到系统

### 临时配置（当前会话）

```bash
export FEISHU_MARKET_WEBHOOK="你的webhook地址"
```

### 永久配置

```bash
# 添加到 bashrc
echo 'export FEISHU_MARKET_WEBHOOK="你的webhook地址"' >> ~/.bashrc

# 重新加载
source ~/.bashrc

# 验证配置
echo $FEISHU_MARKET_WEBHOOK
```

## 步骤7：测试推送

```bash
cd /home/adm29968/.openclaw/workspace/skills/realtime-market

# 测试推送
python3 scripts/feishu_market_push.py 600519
```

如果成功，你会在飞书中收到一条卡片消息。

## 常见问题

### Q1：找不到"添加机器人能力"入口？
A：新版本的飞书开放平台界面可能有所不同，寻找以下关键词：
- "添加能力"
- "机器人"
- "事件订阅"
- "消息推送"

### Q2：Webhook 地址格式不对？
A：正确的格式应该是：
```
https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxxxxxxxxxx
```
如果格式不对，请重新获取。

### Q3：推送失败，提示权限不足？
A：检查以下内容：
1. 应用是否已发布到飞书工作台
2. 机器人权限是否已添加并批准
3. webhook 地址是否正确

### Q4：如何将机器人添加到群聊？
A：
1. 在飞书中打开群聊
2. 点击群设置 → 添加机器人
3. 搜索你的应用名称
4. 添加机器人到群

### Q5：如何获取多个 webhooks（多个群）？
A：
1. 为每个群创建不同的 webhook
2. 可以在飞书开放平台创建多个应用
3. 或者使用同一个应用的不同 webhook

## 配置示例

### 示例 1：个人机器人

```bash
# 配置
export FEISHU_MARKET_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/abc123def456"

# 测试
python3 scripts/feishu_market_push.py 600519
```

### 示例 2：群组机器人

```bash
# 配置群组 webhook
export FEISHU_MARKET_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/xyz789uvw012"

# 推送到群组
python3 scripts/feishu_market_push.py 00700
```

## 快速配置脚本

创建一个配置脚本，方便快速切换：

```bash
#!/bin/bash
# setup_feishu.sh

echo "=== 飞书 Webhook 配置向导 ==="
echo ""
echo "请选择配置类型："
echo "1) 个人机器人"
echo "2) 群组机器人"
echo "3) 自定义 webhook"

read -p "请输入选择 (1-3): " choice

case $choice in
    1)
        webhook="https://open.feishu.cn/open-apis/bot/v2/hook/your_personal_webhook"
        ;;
    2)
        webhook="https://open.feishu.cn/open-apis/bot/v2/hook/your_group_webhook"
        ;;
    3)
        read -p "请输入你的 webhook 地址: " webhook
        ;;
    *)
        echo "无效选择"
        exit 1
        ;;
esac

echo "export FEISHU_MARKET_WEBHOOK=\"$webhook\"" >> ~/.bashrc
echo "✅ 配置已保存到 ~/.bashrc"
echo "✅ 请运行: source ~/.bashrc"
```

使用方法：
```bash
chmod +x setup_feishu.sh
./setup_feishu.sh
```

## 验证配置

配置完成后，运行以下命令验证：

```bash
# 检查环境变量
echo $FEISHU_MARKET_WEBHOOK

# 测试推送
python3 scripts/feishu_market_push.py 600519
```

如果看到"✅ 飞书卡片发送成功"，说明配置正确！

---

**注意**：由于网络限制，当前使用演示数据测试推送功能。配置 webhook 后可以验证推送格式和界面。