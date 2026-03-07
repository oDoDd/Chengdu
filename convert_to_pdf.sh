#!/bin/bash
# 尝试将HTML转换为PDF

HTML_FILE="雅思备考方案_2026-03-03.html"
PDF_FILE="雅思备考方案_2026-03-03.pdf"
MD_FILE="雅思备考方案_2026-03-03.md"

echo "开始转换雅思备考方案为PDF..."
echo "输入文件: $HTML_FILE"
echo "输出文件: $PDF_FILE"
echo ""

# 方法1: 使用wkhtmltopdf（如果可用）
if command -v wkhtmltopdf &> /dev/null; then
    echo "使用 wkhtmltopdf 转换..."
    wkhtmltopdf --page-size A4 --margin-top 20mm --margin-bottom 20mm \
                --margin-left 15mm --margin-right 15mm \
                --encoding "UTF-8" "$HTML_FILE" "$PDF_FILE"
    if [ $? -eq 0 ] && [ -f "$PDF_FILE" ]; then
        echo "✓ 成功生成PDF: $PDF_FILE"
        echo "文件大小: $(du -h "$PDF_FILE" | cut -f1)"
        exit 0
    fi
fi

# 方法2: 使用weasyprint（如果可用）
if command -v weasyprint &> /dev/null; then
    echo "使用 weasyprint 转换..."
    weasyprint "$HTML_FILE" "$PDF_FILE"
    if [ $? -eq 0 ] && [ -f "$PDF_FILE" ]; then
        echo "✓ 成功生成PDF: $PDF_FILE"
        echo "文件大小: $(du -h "$PDF_FILE" | cut -f1)"
        exit 0
    fi
fi

# 方法3: 使用pandoc（如果可用）
if command -v pandoc &> /dev/null; then
    echo "使用 pandoc 转换..."
    pandoc "$MD_FILE" -o "$PDF_FILE" --pdf-engine=xelatex -V mainfont="SimSun" -V geometry:margin=2cm
    if [ $? -eq 0 ] && [ -f "$PDF_FILE" ]; then
        echo "✓ 成功生成PDF: $PDF_FILE"
        echo "文件大小: $(du -h "$PDF_FILE" | cut -f1)"
        exit 0
    fi
fi

# 方法4: 使用文本文件作为备用
echo "无法找到PDF转换工具，创建文本版本..."
TEXT_FILE="雅思备考方案_2026-03-03.txt"
cp "$MD_FILE" "$TEXT_FILE"
echo "✓ 创建了文本版本: $TEXT_FILE"
echo "文件大小: $(du -h "$TEXT_FILE" | cut -f1)"
echo ""
echo "您可以通过以下方式获取PDF:"
echo "1. 使用浏览器的打印功能将HTML页面保存为PDF"
echo "2. 使用在线转换工具将HTML转换为PDF"
echo "3. 使用文本版本自行格式化"

exit 1