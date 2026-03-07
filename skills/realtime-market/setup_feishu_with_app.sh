#!/bin/bash
# 飞书机器人 Webhook 配置脚本（使用已有应用信息）

echo "🔧 飞书机器人配置"
echo "================================"
echo ""

# 已知的应用信息
APP_ID="cli_a92c579ef5a11bc2"
APP_SECRET="9MCq9uAJk60y1Q9fW6rvVeu8vFvaoxHC"

echo "✅ 应用信息："
echo "   App ID: $APP_ID"
echo "   App Secret: ${APP_SECRET:0:4}****"
echo ""

# 获取 Webhook 地址
echo "📋 请获取 Webhook 地址："
echo ""
echo "方法1 - 飞书开放平台："
echo "   1. 访问 https://open.feishu.cn/"
echo "   2. 使用 App ID: $APP_ID 登录"
echo "   3. 进入你的应用管理"
echo "   4. 找到 '事件与回调' 或 '机器人管理'"
echo "   5. 添加自定义机器人 webhook"
echo "   6. 复制生成的 Webhook URL"
echo ""
echo "方法2 - 使用已有 webhook："
echo "   如果你已经有 webhook 地址，直接输入"
echo ""

read -p "请输入 Webhook URL: " webhook_url

# 验证格式
if [[ ! $webhook_url =~ ^https://open\.feishu\.cn/open-apis/bot/v2/hook/ ]]; then
    echo ""
    echo "⚠️  警告：Webhook URL 格式可能不正确"
    echo "   正确格式：https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxx"
    echo ""
    read -p "是否继续？(y/n): " continue
    if [ "$continue" != "y" ] && [ "$continue" != "Y" ]; then
        echo "❌ 配置已取消"
        exit 1
    fi
fi

# 保存配置
echo ""
echo "💾 保存配置..."

# 删除旧配置
if grep -q "FEISHU_MARKET_WEBHOOK" ~/.bashrc; then
    sed -i '/FEISHU_MARKET_WEBHOOK/d' ~/.bashrc
fi

# 添加新配置
echo "" >> ~/.bashrc
echo "# 飞书行情机器人 Webhook 配置" >> ~/.bashrc
echo "export FEISHU_MARKET_WEBHOOK=\"$webhook_url\"" >> ~/.bashrc

echo "✅ 配置已保存到 ~/.bashrc"
echo ""

# 测试推送
read -p "🧪 是否立即测试推送？(y/n): " test

if [ "$test" = "y" ] || [ "$test" = "Y" ]; then
    echo ""
    echo "🧪 正在测试推送..."
    
    # 重新加载环境变量
    export FEISHU_MARKET_WEBHOOK="$webhook_url"
    
    # 测试推送
    cd /home/adm29968/.openclaw/workspace/skills/realtime-market
    python3 scripts/feishu_market_push.py 600519
    
    echo ""
    echo "✅ 测试完成"
    echo ""
    echo "💡 如果没有收到消息，请检查："
    echo "   1. Webhook 地址是否正确"
    echo "   2. 机器人是否已添加到聊天"
    echo "   3. 应用权限是否已批准"
else
    echo "💡 配置完成后，请运行："
    echo "   source ~/.bashrc"
    echo ""
    echo "🧪 测试推送："
    echo "   cd /home/adm29968/.openclaw/workspace/skills/realtime-market"
    echo "   export FEISHU_MARKET_WEBHOOK=\"$webhook_url\""
    echo "   python3 scripts/feishu_market_push.py 600519"
fi

echo ""
echo "================================"
echo "🎉 配置完成！"
echo ""
echo "📚 查看详细配置指南："
echo "   cat /home/adm29968/.openclaw/workspace/skills/realtime-market/飞书Webhook配置指南.md"