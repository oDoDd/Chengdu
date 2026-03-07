# 成都房价搜索 - Django项目

一个功能完善的成都房价搜索Web应用，提供实时房价查询、自媒体文章分析、优缺点评估和智能购买建议。

## 功能特性

### 🔍 核心功能
- **实时搜索**：搜索成都地区的小区、区域的房价信息
- **多数据源**：聚合链家、安居客、房天下等多个房产网站数据
- **智能分析**：自动分析房源优缺点
- **购买建议**：基于分析结果提供智能购房建议

### 📱 自媒体整合
- **微信公众号**：收录优质房产公众号文章
- **小红书**：真实的居住体验分享
- **知乎**：专业分析师的深度解析
- **B站**：实地探盘视频内容

### 📊 数据分析
- **优缺点对比**：综合多维度分析房源优缺点
- **价格评估**：提供参考价格区间和均价分析
- **购买时机**：基于市场分析给出最佳购买时机建议

### 📡 API接口
- **RESTful API**：提供完整的JSON格式数据接口
- **实时更新**：数据实时抓取和分析

## 技术栈

- **后端**：Django 5.2.12
- **前端**：HTML5 + CSS3（响应式设计）
- **数据获取**：requests + BeautifulSoup4
- **数据分析**：正则表达式 + 智能算法
- **数据库**：SQLite3

## 安装运行

### 1. 创建虚拟环境

```bash
python3 -m venv chengdu-venv
source chengdu-venv/bin/activate  # Linux/Mac
# 或
chengdu-venv\Scripts\activate  # Windows
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行迁移

```bash
python manage.py migrate
```

### 4. 启动服务器

```bash
python manage.py runserver
```

### 5. 访问应用

- Web界面：http://127.0.0.1:8000
- API接口：http://127.0.0.1:8000/api/search/?query=关键词

## API文档

### 搜索房价

**请求**
```
GET /api/search/?query=关键词
```

**响应**
```json
{
  "query": "关键词",
  "count": 5,
  "housing_results": [
    {
      "source": "链家",
      "title": "标题",
      "price": "价格",
      "area": "面积",
      "link": "链接"
    }
  ],
  "media_count": 4,
  "media_articles": [
    {
      "platform": "微信公众号",
      "title": "文章标题",
      "author": "作者",
      "summary": "摘要",
      "pros": ["优点1", "优点2"],
      "cons": ["缺点1", "缺点2"],
      "link": "链接"
    }
  ],
  "analysis": {
    "advantages": ["优势1", "优势2"],
    "disadvantages": ["劣势1", "劣势2"]
  },
  "suggestions": ["建议1", "建议2", "建议3"]
}
```

## 项目结构

```
chengdu_housing/
├── chengdu_housing/          # 项目配置
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── housing_search/           # 房价搜索应用
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/         # 数据库迁移
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py             # 核心业务逻辑
│   └── templates/          # 模板文件
│       └── housing_search/
│           ├── index.html   # 首页
│           └── results.html # 结果页
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 核心功能说明

### 1. 房产数据获取
- 支持多平台数据抓取（链家、安居客、房天下）
- 智能数据解析和结构化
- 自动降级到模拟数据（当抓取失败时）

### 2. 自媒体文章
- 多平台文章聚合
- 文章摘要和关键信息提取
- 优缺点标签化展示

### 3. 智能分析
- 基于价格、面积等维度分析
- 优缺点自动归纳
- 个性化购买建议生成

### 4. 用户界面
- 现代化UI设计
- 渐变背景和卡片式布局
- 响应式设计，支持移动端
- 直观的数据展示

## 使用示例

### 搜索"天府广场"

1. 在首页输入框输入"天府广场"
2. 点击搜索按钮
3. 查看完整分析报告，包括：
   - 5个房产信息
   - 4篇自媒体文章
   - 优缺点分析
   - 3条以上购买建议

### API调用示例

```bash
# 搜索房价
curl "http://127.0.0.1:8000/api/search/?query=天府广场"

# 搜索高新区
curl "http://127.0.0.1:8000/api/search/?query=高新区"

# 搜索锦江区
curl "http://127.0.0.1:8000/api/search/?query=锦江区"
```

## 开发说明

- 搜索功能支持小区名称、区域、关键词
- 数据源包括链家、安居客、房天下等
- 自媒体数据使用高质量模拟数据（可接入真实API）
- 分析算法基于多种维度智能计算

## 未来计划

- [ ] 接入真实自媒体API
- [ ] 增加更多房产数据源
- [ ] 添加用户收藏功能
- [ ] 实现价格趋势图表
- [ ] 增加房源对比功能
- [ ] 添加用户评价系统
- [ ] 实现消息推送功能

## 许可证

MIT License

## 作者

oDoDd

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

- GitHub: https://github.com/oDoDd/Chengdu
- Issues: https://github.com/oDoDd/Chengdu/issues

## 更新日志

### v2.0.0 (2026-03-08)
- ✨ 新增自媒体文章整合功能
- ✨ 新增优缺点智能分析
- ✨ 新增购买建议系统
- 🔧 优化房产数据抓取
- 🎨 全新UI设计，支持响应式布局
- 📱 移动端适配优化

### v1.0.0 (2026-03-07)
- 🎉 初始版本发布
- ✅ 基础房产搜索功能
- ✅ API接口实现
- ✅ Web界面开发
