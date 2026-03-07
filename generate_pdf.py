#!/usr/bin/env python3
"""
将Markdown文件转换为PDF
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors

def markdown_to_pdf(md_file, pdf_file):
    """将Markdown文件转换为PDF"""
    
    # 读取Markdown文件
    try:
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"错误：找不到文件 {md_file}")
        return False
    
    # 创建PDF文档
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # 获取样式
    styles = getSampleStyleSheet()
    
    # 自定义样式
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.HexColor('#2c3e50'),
        alignment=1  # 居中
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=18,
        spaceAfter=20,
        textColor=colors.HexColor('#34495e')
    )
    
    section_style = ParagraphStyle(
        'CustomSection',
        parent=styles['Heading3'],
        fontSize=14,
        spaceAfter=15,
        textColor=colors.HexColor('#16a085')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=12,
        leading=14
    )
    
    code_style = ParagraphStyle(
        'CustomCode',
        parent=styles['Code'],
        fontSize=10,
        spaceAfter=10,
        fontName='Courier',
        backColor=colors.HexColor('#f8f9fa'),
        borderColor=colors.HexColor('#dee2e6'),
        borderWidth=1,
        borderPadding=5,
        leftIndent=10
    )
    
    # 解析Markdown内容并转换为Paragraph对象
    story = []
    
    lines = content.split('\n')
    in_code_block = False
    code_content = []
    
    for line in lines:
        line = line.rstrip()
        
        # 跳过空行
        if not line:
            if not in_code_block:
                story.append(Spacer(1, 12))
            continue
        
        # 处理代码块
        if line.startswith('```'):
            if in_code_block:
                # 结束代码块
                code_text = '<font name="Courier">' + '<br/>'.join(code_content) + '</font>'
                story.append(Paragraph(code_text, code_style))
                code_content = []
                in_code_block = False
            else:
                # 开始代码块
                in_code_block = True
            continue
        
        if in_code_block:
            code_content.append(line)
            continue
        
        # 处理标题
        if line.startswith('# '):
            story.append(Paragraph(line[2:], title_style))
        elif line.startswith('## '):
            story.append(Paragraph(line[3:], subtitle_style))
        elif line.startswith('### '):
            story.append(Paragraph(line[4:], section_style))
        elif line.startswith('#### '):
            story.append(Paragraph(line[5:], styles['Heading4']))
        elif line.startswith('##### '):
            story.append(Paragraph(line[6:], styles['Heading5']))
        elif line.startswith('###### '):
            story.append(Paragraph(line[7:], styles['Heading6']))
        # 处理列表项
        elif line.startswith('- ') or line.startswith('* '):
            bullet_text = '• ' + line[2:]
            story.append(Paragraph(bullet_text, normal_style))
        elif line.startswith('  - ') or line.startswith('  * '):
            bullet_text = '  ◦ ' + line[4:]
            story.append(Paragraph(bullet_text, normal_style))
        # 处理分割线
        elif line.startswith('---') or line.startswith('***') or line.startswith('___'):
            story.append(Spacer(1, 24))
            story.append(Paragraph('-' * 50, ParagraphStyle(
                'Divider',
                parent=styles['Normal'],
                alignment=1,
                textColor=colors.gray
            )))
            story.append(Spacer(1, 24))
        # 普通文本
        else:
            # 简单处理加粗和斜体
            processed_line = line
            processed_line = processed_line.replace('**', '<b>').replace('**', '</b>')
            processed_line = processed_line.replace('*', '<i>').replace('*', '</i>')
            processed_line = processed_line.replace('`', '<font name="Courier">').replace('`', '</font>')
            
            story.append(Paragraph(processed_line, normal_style))
    
    # 构建PDF
    try:
        doc.build(story)
        print(f"成功生成PDF文件：{pdf_file}")
        print(f"文件大小：{os.path.getsize(pdf_file)} 字节")
        return True
    except Exception as e:
        print(f"生成PDF时出错：{e}")
        return False

def main():
    """主函数"""
    md_file = "雅思备考方案_2026-03-03.md"
    pdf_file = "雅思备考方案_2026-03-03.pdf"
    
    print("开始生成雅思备考方案PDF...")
    print(f"输入文件：{md_file}")
    print(f"输出文件：{pdf_file}")
    print("-" * 50)
    
    if not os.path.exists(md_file):
        print(f"错误：找不到Markdown文件 {md_file}")
        sys.exit(1)
    
    success = markdown_to_pdf(md_file, pdf_file)
    
    if success:
        print("-" * 50)
        print("PDF生成完成！")
        print("您可以通过以下方式下载：")
        print(f"1. 直接下载：{pdf_file}")
        print("2. 或使用文件传输工具")
    else:
        print("PDF生成失败")
        sys.exit(1)

if __name__ == "__main__":
    main()