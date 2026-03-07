#!/usr/bin/env python3
"""
邮件发送行情数据脚本
使用 QQ 邮箱 SMTP 服务器发送实时行情
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
import sys
import os

# 导入行情数据获取器
sys.path.append('/home/adm29968/.openclaw/workspace/skills/realtime-market/scripts')
from market_data import MarketDataFetcher

class EmailMarketPusher:
    """邮件行情推送器"""
    
    def __init__(self, smtp_server="smtp.qq.com", smtp_port=465):
        """
        初始化推送器
        smtp_server: SMTP 服务器
        smtp_port: SMTP 端口
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
    
    def send_text_email(self, sender_email, sender_password, receiver_email, subject, content):
        """发送文本邮件"""
        try:
            # 创建邮件
            msg = MIMEMultipart('mixed')
            msg['From'] = Header(sender_email)
            msg['To'] = Header(receiver_email)
            msg['Subject'] = Header(subject, 'utf-8')
            
            # 添加正文
            text_part = MIMEText(content, 'plain', 'utf-8')
            msg.attach(text_part)
            
            # 发送邮件
            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port) as server:
                server.login(sender_email, sender_password)
                server.sendmail(sender_email, receiver_email, msg.as_string())
            
            print("✅ 邮件发送成功！")
            print(f"   发件人: {sender_email}")
            print(f"   收件人: {receiver_email}")
            print(f"   主题: {subject}")
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {str(e)}")
            return False
    
    def send_market_email(self, sender_email, sender_password, receiver_email, market_data):
        """发送行情邮件"""
        if not market_data or market_data.get('error'):
            subject = "❌ 行情数据获取失败"
            content = "无法获取市场数据，请检查股票代码或网络连接。"
            return self.send_text_email(sender_email, sender_password, receiver_email, subject, content)
        
        symbol = market_data['symbol']
        name = market_data['name']
        current = market_data['price'] if market_data.get('price') else market_data['current']
        change = market_data['change']
        change_percent = market_data['change_percent']
        
        # 判断涨跌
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
        
        # 创建邮件内容
        subject = f"📈 {name} ({symbol}) 实时行情 - {trend}"
        
        content = f"""
========================================
📊 实时行情报告
========================================

🏷️  股票名称: {name}
🏷️  股票代码: {symbol}

💰  当前价格: {current:.2f}
📊  涨跌幅度: {change_str} {trend}

📈  今日最高: {market_data['high']:.2f}
📉  今日最低: {market_data['low']:.2f}

📦  成交数量: {market_data['volume']:,}
💵  成交金额: {market_data['amount']/100000000:.2f} 亿元

⏰  更新时间: {market_data.get('timestamp', '')}

========================================
💡  投资有风险，入市需谨慎
========================================

---
本邮件由 OpenClaw 自动发送
发送时间: {market_data.get('timestamp', '')}
"""
        
        return self.send_text_email(sender_email, sender_password, receiver_email, subject, content)

def main():
    """主函数"""
    if len(sys.argv) < 5:
        print("使用方法: python3 email_market_push.py <股票代码> <发件人邮箱> <邮箱授权码> <收件人邮箱>")
        print("示例: python3 email_market_push.py 600519 your@qq.com your_password 1318272142@qq.com")
        print("")
        print("注意: 邮箱授权码需要在 QQ 邮箱设置中获取，不是登录密码")
        sys.exit(1)
    
    # 获取参数
    symbol = sys.argv[1]
    sender_email = sys.argv[2]
    sender_password = sys.argv[3]
    receiver_email = sys.argv[4]
    
    print(f"📊 开始获取 {symbol} 行情并发送邮件...")
    
    # 获取行情数据
    fetcher = MarketDataFetcher()
    data = fetcher.get_stock_data(symbol)
    if not data:
        data = fetcher.get_futures_data(symbol)
    
    if data:
        # 发送邮件
        pusher = EmailMarketPusher()
        success = pusher.send_market_email(sender_email, sender_password, receiver_email, data)
        
        if success:
            print("✅ 操作完成！")
        else:
            print("❌ 邮件发送失败，请检查邮箱配置")
    else:
        print("❌ 无法获取行情数据")

if __name__ == "__main__":
    main()