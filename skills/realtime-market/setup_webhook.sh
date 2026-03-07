#!/bin/bash
# 飞书 Webhook 快速配置脚本

echo "🔧 飞书 Webhook 配置向导"
echo "================================"
echo ""

# 检查是否已有配置
if [ -n "$FEISHU_MARKET_WEBHOOK" ]; then
    echo "⚠️  当前已配置："
    echo "   $FEISHU_MARKET_WEBHOOK"
    echo ""
    read -p "是否要更新配置？(y/n): " update
    if [ "$update" != "y" ] && [ "$update" != "Y" ]; then
        echo "❌ 配置已取消"
        exit 0
    fi
fi

echo ""
echo "📋 请选择配置方式："
echo "1) 手动输入 webhook 地址"
echo "2) 使用配置文件"
echo "3) 查看配置指南"
echo ""
read -p "请输入选择 (1-3): " choice

case $choice in
    1)
        echo ""
        echo "📝 请输入你的飞书 Webhook 地址："
        echo "   格式：https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxx"
        read -p "   Webhook: " webhook
        
        # 验证格式
        if [[ ! $webhook =~ ^https://open\.feishu\.cn/open-apis/bot/v2/hook/ ]]; then
            echo "⚠️  警告：Webhook 格式可能不正确"
            read -p "   是否继续？(y/n): " continue
            if [ "$continue" != "y" ] && [ "$continue" != "Y" ]; then
                echo "❌ 配置已取消"
                exit 1
            fi
        fi
        ;;
    
    2)
        echo ""
        echo "📝 请选择配置文件："
        echo "   1) 个人机器人 (personal)"
        echo "   2) 群组机器人 (group)"
        read -p "   选择: " file_choice
        
        if [ "$file_choice" = "1" ]; then
            echo ""
            echo "⚠️  请先创建 personal-webhook.txt 文件"
            echo "   文件位置: /home/adm29968/.openclaw/workspace/skills/realtime-market/"
            read -p "   Webhook: " webhook
        elif [ "$file_choice" = "2" ]; then
            echo ""
            echo "⚠️  请先创建 group-webhook.txt 文件"
            echo "   文件位置: /home/adm29968/.openclaw/workspace/skills/realtime-market/"
            read -p "   Webhook: " webhook
        else
            echo "❌ 无效选择"
            exit 1
        fi
        ;;
    
    3)
        echo ""
        echo "📖 查看详细配置指南："
        echo "   cat /home/adm29968/.openclaw/workspace/skills/realtime-market/飞书Webhook配置指南.md"
        cat /home/adm29968/.openclaw/workspace/skills/realtime-market/飞书Webhook配置指南.md
        echo ""
        echo "💡 配置完成后，重新运行此脚本"
        exit 0
        ;;
    
    *)
        echo "❌ 无效选择"
        exit 1
        ;;
esac

# 保存配置
echo ""
echo "💾 保存配置..."

# 添加到 .bashrc（如果已存在则先删除）
if grep -q "FEISHU_MARKET_WEBHOOK" ~/.bashrc; then
    # 删除旧配置
    sed -i '/FEISHU_MARKET_WEBHOOK/d' ~/.bashrc
fi

# 添加新配置
echo "" >> ~/.bashrc
echo "# 飞书行情机器人 Webhook 配置" >> ~/.bashrc
echo "export FEISHU_MARKET_WEBHOOK=\"$webhook\"" >> ~/.bashrc

echo "✅ 配置已保存到 ~/.bashrc"
echo ""

# 询问是否立即测试
read -p "🧪 是否立即测试推送？(y/n): " test

if [ "$test" = "y" ] || [ "$test" = "Y" ]; then
    echo ""
    echo "🧪 正在测试推送..."
    
    # 重新加载环境变量
    export FEISHU_MARKET_WEBHOOK="$webhook"
    
    # 测试推送
    cd /home/adm29968/.openclaw/workspace/skills/realtime-market
    python3 scripts/feishu_market_push.py 600519
    
    echo ""
    echo "✅ 测试完成"
    echo "💡 如果没有收到消息，请检查："
    echo "   1. Webhook 地址是否正确"
    echo "   2. 飞书应用权限是否已批准"
    echo "   3. 机器人是否已添加到聊天"
else
    echo "💡 配置完成后，请运行："
    echo "   source ~/.bashrc"
    echo ""
    echo "🧪 测试推送："
    echo "   cd /home/adm29968/.openclaw/workspace/skills/realtime-market"
    echo "   python3 scripts/feishu_market_push.py 600519"
fi

echo ""
echo "================================"
echo "🎉 配置完成！"