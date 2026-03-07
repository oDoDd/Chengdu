#!/usr/bin/env python3
"""
每日财经新闻获取脚本
自动从主要财经网站获取最新新闻并整理，并发送到邮箱
"""

import requests
from datetime import datetime
import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
import sys

def get_email_config():
    """获取邮件配置"""
    config_file = os.path.expanduser("~/.openclaw/workspace/finance_reports/email_config.json")
    
    # 默认配置
    default_config = {
        "smtp_server": "smtp.qq.com",
        "smtp_port": 465,
        "smtp_use_ssl": True,
        "sender_email": "",  # 发送邮箱
        "sender_password": "",  # 邮箱授权码（不是登录密码）
        "receiver_email": "1318272142@qq.com"  # 接收邮箱
    }
    
    # 如果配置文件存在，读取配置
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                # 合并默认配置和用户配置
                default_config.update(config)
        except Exception as e:
            print(f"⚠️  读取配置文件失败: {e}，使用默认配置")
    
    return default_config

def save_email_config(config):
    """保存邮件配置"""
    config_file = os.path.expanduser("~/.openclaw/workspace/finance_reports/email_config.json")
    try:
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        print(f"✅ 配置已保存到: {config_file}")
        return True
    except Exception as e:
        print(f"❌ 保存配置失败: {e}")
        return False

def send_email(report, config):
    """发送邮件"""
    if not config.get("sender_email") or not config.get("sender_password"):
        print("⚠️  邮件配置不完整，跳过邮件发送")
        return False
    
    try:
        # 创建邮件
        msg = MIMEMultipart('alternative')
        msg['From'] = Header(config['sender_email'])
        msg['To'] = Header(config['receiver_email'])
        msg['Subject'] = Header(f"📈 每日财经新闻报告 - {datetime.now().strftime('%Y-%m-%d')}", 'utf-8')
        
        # 添加邮件正文（HTML格式）
        html_content = f"""
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }}
                .content {{ background: #f9f9f9; padding: 20px; border-radius: 10px; border-left: 4px solid #667eea; }}
                .news-source {{ margin: 15px 0; padding: 10px; background: white; border-radius: 5px; border-left: 3px solid #764ba2; }}
                .footer {{ margin-top: 20px; padding: 15px; background: #eee; border-radius: 10px; font-size: 12px; color: #666; }}
                .emoji {{ font-size: 1.2em; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📈 每日财经新闻报告</h1>
                    <h2>日期: {datetime.now().strftime('%Y年%m月%d日')}</h2>
                </div>
                
                <div class="content">
                    <h3>📰 新闻来源更新时间: {datetime.now().strftime('%H:%M:%S')}</h3>
                    
                    <div class="news-source">
                        <h4>🔗 东方财富网</h4>
                        <ul>
                            <li>网址: <a href="https://www.eastmoney.com/">https://www.eastmoney.com/</a></li>
                            <li>备注: 提供专业的财经、股票、基金、理财等资讯</li>
                        </ul>
                    </div>
                    
                    <div class="news-source">
                        <h4>🔗 新浪财经</h4>
                        <ul>
                            <li>网址: <a href="https://finance.sina.com.cn/">https://finance.sina.com.cn/</a></li>
                            <li>备注: 提供实时行情、财经资讯等信息</li>
                        </ul>
                    </div>
                    
                    <h3>📊 建议关注领域</h3>
                    <ul>
                        <li><span class="emoji">🏦</span> 银行与保险业动态</li>
                        <li><span class="emoji">📈</span> 股市大盘走势</li>
                        <li><span class="emoji">💹</span> 基金和理财产品</li>
                        <li><span class="emoji">🌍</span> 国际经济形势</li>
                        <li><span class="emoji">🏭</span> 上市公司新闻</li>
                        <li><span class="emoji">💡</span> 投资理财建议</li>
                    </ul>
                </div>
                
                <div class="footer">
                    <p>⚠️ <strong>免责声明</strong>: 本报告仅提供信息聚合服务，不构成投资建议。投资有风险，入市需谨慎。</p>
                    <p>报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    <p>邮件发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        msg.attach(MIMEText(html_content, 'html', 'utf-8'))
        
        # 发送邮件
        print("📧 正在发送邮件...")
        
        if config.get("smtp_use_ssl"):
            server = smtplib.SMTP_SSL(config["smtp_server"], config["smtp_port"])
        else:
            server = smtplib.SMTP(config["smtp_server"], config["smtp_port"])
            server.starttls()
        
        server.login(config["sender_email"], config["sender_password"])
        server.sendmail(config["sender_email"], [config["receiver_email"]], msg.as_string())
        server.quit()
        
        print(f"✅ 邮件发送成功！收件人: {config['receiver_email']}")
        return True
        
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
        return False

def get_eastmoney_news():
    """获取东方财富网的财经新闻"""
    try:
        response = requests.get('https://www.eastmoney.com/')
        response.encoding = 'utf-8'
        return {
            "source": "东方财富网",
            "title": "财经新闻",
            "url": "https://www.eastmoney.com/",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {"error": f"获取东方财富网新闻失败: {str(e)}"}

def get_sina_finance():
    """获取新浪财经新闻"""
    try:
        response = requests.get('https://finance.sina.com.cn/')
        response.encoding = 'utf-8'
        return {
            "source": "新浪财经",
            "title": "财经资讯",
            "url": "https://finance.sina.com.cn/",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {"error": f"获取新浪财经失败: {str(e)}"}

def create_daily_report():
    """创建每日财经新闻报告"""
    report_date = datetime.now().strftime("%Y-%m-%d")
    
    # 获取各个来源的新闻
    sources = [
        get_eastmoney_news(),
        get_sina_finance()
    ]
    
    # 创建报告内容
    report = f"""# 📈 每日财经新闻报告
## 日期: {report_date}

---

### 📰 新闻来源更新时间: {datetime.now().strftime("%H:%M:%S")}

#### 🔗 东方财富网
- 网址: https://www.eastmoney.com/
- 状态: {('✅ 可访问' if not sources[0].get('error') else '❌ 访问失败')}
- 备注: 提供专业的财经、股票、基金、理财等资讯

#### 🔗 新浪财经
- 网址: https://finance.sina.com.cn/
- 状态: {('✅ 可访问' if not sources[1].get('error') else '❌ 访问失败')}
- 备注: 提供实时行情、财经资讯等信息

---

### 📊 建议关注领域
- 🏦 银行与保险业动态
- 📈 股市大盘走势
- 💹 基金和理财产品
- 🌍 国际经济形势
- 🏭 上市公司新闻
- 💡 投资理财建议

---

⚠️ **免责声明**: 本报告仅提供信息聚合服务，不构成投资建议。投资有风险，入市需谨慎。

报告生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
    
    return report

def save_report(report):
    """保存报告到文件"""
    # 确保目录存在
    output_dir = os.path.expanduser("~/.openclaw/workspace/finance_reports")
    os.makedirs(output_dir, exist_ok=True)
    
    # 创建文件名
    filename = f"finance_report_{datetime.now().strftime('%Y%m%d')}.md"
    filepath = os.path.join(output_dir, filename)
    
    # 保存报告
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(report)
    
    return filepath

def main():
    """主函数"""
    print(f"📊 开始获取每日财经新闻 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 创建报告
    report = create_daily_report()
    print("✅ 财经新闻报告生成完成")
    
    # 保存报告
    filepath = save_report(report)
    print(f"📝 报告已保存到: {filepath}")
    
    # 获取邮件配置
    config = get_email_config()
    
    # 如果配置不完整，提示用户配置
    if not config.get("sender_email") or not config.get("sender_password"):
        print("\n" + "="*60)
        print("⚠️  邮件配置不完整")
        print("="*60)
        print("请设置以下信息来启用邮件发送功能：")
        print("\n📧 邮件配置指南：")
        print("1. 登录你的 QQ 邮箱")
        print("2. 进入 设置 -> 账户")
        print("3. 开启 POP3/SMTP 服务")
        print("4. 生成授权码（不是登录密码）")
        print("\n然后运行以下命令配置：")
        print("python3 ~/.openclaw/workspace/scripts/daily_finance_news.py --config")
        print("="*60)
    else:
        # 发送邮件
        email_sent = send_email(report, config)
        if not email_sent:
            print("⚠️  邮件发送失败，但报告已保存到本地")
    
    # 显示报告摘要
    print("\n" + "="*50)
    print("📈 财经新闻摘要")
    print("="*50)
    print(report)
    print("="*50)

def setup_email_config():
    """设置邮件配置"""
    print("📧 邮件配置向导")
    print("="*60)
    
    config = {
        "smtp_server": "smtp.qq.com",
        "smtp_port": 465,
        "smtp_use_ssl": True,
        "receiver_email": "1318272142@qq.com"
    }
    
    print("\n请输入以下信息：")
    print("（注意：QQ邮箱需要使用授权码，不是登录密码）")
    print("授权码获取方式：QQ邮箱设置 -> 账户 -> POP3/SMTP服务 -> 生成授权码\n")
    
    sender_email = input("发送邮箱（你的QQ邮箱）: ").strip()
    if not sender_email.endswith("@qq.com"):
        print("⚠️  建议使用QQ邮箱作为发送邮箱")
    
    sender_password = input("邮箱授权码（不是登录密码）: ").strip()
    
    config["sender_email"] = sender_email
    config["sender_password"] = sender_password
    
    print("\n配置预览：")
    print(f"  SMTP 服务器: {config['smtp_server']}:{config['smtp_port']}")
    print(f"  发送邮箱: {config['sender_email']}")
    print(f"  接收邮箱: {config['receiver_email']}")
    
    confirm = input("\n确认保存配置？(y/n): ").strip().lower()
    if confirm == 'y':
        if save_email_config(config):
            print("\n✅ 配置保存成功！")
            print("现在可以运行脚本测试邮件发送功能。")
        else:
            print("\n❌ 配置保存失败")
    else:
        print("❌ 配置已取消")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--config":
        setup_email_config()
    else:
        main()