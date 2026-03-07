#!/bin/bash
# 邮件推送配置脚本

echo "📧 邮件推送配置向导"
echo "================================"
echo ""

# 默认收件人
RECEIVER_EMAIL="1318272142@qq.com"

echo "📋 配置信息："
echo "   收件人: $RECEIVER_EMAIL"
echo "   SMTP: smtp.qq.com"
echo "   端口: 465 (SSL)"
echo ""

# 检查是否已有配置
if [ -n "$EMAIL_SENDER" ] && [ -n "$EMAIL_PASSWORD" ]; then
    echo "⚠️  当前已配置："
    echo "   发件人: $EMAIL_SENDER"
    echo "   授权码: ${EMAIL_PASSWORD:0:4}****"
    echo ""
    read -p "是否要更新配置？(y/n): " update
    if [ "$update" != "y" ] && [ "$update" != "Y" ]; then
        echo "❌ 配置已取消"
        exit 0
    fi
fi

echo ""
echo "📝 请输入发件人邮箱信息："
echo "   注意：建议使用 QQ 邮箱，需要获取授权码"
echo ""

# 输入发件人邮箱
read -p "   发件人邮箱 (例如: your@qq.com): " sender_email

if [[ ! $sender_email =~ @qq\.com$ ]]; then
    echo "⚠️  提示：QQ 邮箱配置最简单，其他邮箱需要不同的 SMTP 配置"
    read -p "   是否继续？(y/n): " continue
    if [ "$continue" != "y" ] && [ "$continue" != "Y" ]; then
        echo "❌ 配置已取消"
        exit 1
    fi
fi

# 输入授权码
echo ""
echo "📋 如何获取 QQ 邮箱授权码："
echo "   1. 登录 QQ 邮箱: https://mail.qq.com"
echo "   2. 进入 设置 -> 账户"
echo "   3. 找到 POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务"
echo "   4. 开启 POP3/SMTP 服务"
echo "   5. 生成 16 位授权码（不是登录密码）"
echo ""

read -p "   邮箱授权码: " sender_password

if [ ${#sender_password} -lt 16 ]; then
    echo "⚠️  警告：授权码应该是 16 位，确认输入正确"
    read -p "   是否继续？(y/n): " continue
    if [ "$continue" != "y" ] && [ "$continue" != "Y" ]; then
        echo "❌ 配置已取消"
        exit 1
    fi
fi

# 保存配置
echo ""
echo "💾 保存配置..."

# 删除旧配置
if grep -q "EMAIL_SENDER" ~/.bashrc; then
    sed -i '/EMAIL_SENDER/d' ~/.bashrc
fi
if grep -q "EMAIL_PASSWORD" ~/.bashrc; then
    sed -i '/EMAIL_PASSWORD/d' ~/.bashrc
fi
if grep -q "EMAIL_RECEIVER" ~/.bashrc; then
    sed -i '/EMAIL_RECEIVER/d' ~/.bashrc
fi

# 添加新配置
echo "" >> ~/.bashrc
echo "# 行情邮件推送配置" >> ~/.bashrc
echo "export EMAIL_SENDER=\"$sender_email\"" >> ~/.bashrc
echo "export EMAIL_PASSWORD=\"$sender_password\"" >> ~/.bashrc
echo "export EMAIL_RECEIVER=\"$RECEIVER_EMAIL\"" >> ~/.bashrc

echo "✅ 配置已保存到 ~/.bashrc"
echo ""

# 询问是否立即测试
read -p "🧪 是否立即测试发送？(y/n): " test

if [ "$test" = "y" ] || [ "$test" = "Y" ]; then
    echo ""
    echo "🧪 正在测试邮件发送..."
    
    # 重新加载环境变量
    export EMAIL_SENDER="$sender_email"
    export EMAIL_PASSWORD="$sender_password"
    export EMAIL_RECEIVER="$RECEIVER_EMAIL"
    
    # 测试发送茅台行情
    cd /home/adm29968/.openclaw/workspace/skills/realtime-market
    python3 scripts/email_market_push.py 600519 "$EMAIL_SENDER" "$EMAIL_PASSWORD" "$EMAIL_RECEIVER"
    
    echo ""
    echo "✅ 测试完成"
    echo "💡 请检查邮箱：$RECEIVER_EMAIL"
    echo "💡 如果没有收到邮件，请检查："
    echo "   1. 邮箱授权码是否正确"
    echo "   2. SMTP 服务是否已开启"
    echo "   3. 发件人邮箱是否正确"
else
    echo "💡 配置完成后，请运行："
    echo "   source ~/.bashrc"
    echo ""
    echo "🧪 发送行情："
    echo "   cd /home/adm29968/.openclaw/workspace/skills/realtime-market"
    echo "   python3 scripts/email_market_push.py 600519 \$EMAIL_SENDER \$EMAIL_PASSWORD \$EMAIL_RECEIVER"
fi

echo ""
echo "================================"
echo "🎉 配置完成！"
echo ""
echo "📚 查看详细配置指南："
echo "   cat /home/adm29968/.openclaw/workspace/finance_reports/邮件配置指南.md"