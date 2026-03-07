# 成都房价搜索 - Django项目

一个基于Django的成都房价搜索Web应用，提供实时房价查询功能。

## 功能特性

- 🔍 **实时搜索**：搜索成都地区的小区、区域的房价信息
- 📡 **API接口**：提供RESTful API供第三方调用
- 🎨 **美观界面**：现代化的UI设计，响应式布局
- 📊 **多数据源**：聚合多个房产网站的数据

## 技术栈

- **后端**：Django 5.2.12
- **前端**：HTML5 + CSS3
- **数据获取**：requests + BeautifulSoup4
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
  "count": 3,
  "results": [
    {
      "title": "标题",
      "price": "价格",
      "area": "面积",
      "source": "来源",
      "location": "位置",
      "type": "类型"
    }
  ]
}
```

## 项目结构

```
chengdu_housing/
├── chengdu_housing/          # 项目配置
├── housing_search/           # 房价搜索应用
│   ├── templates/           # 模板文件
│   ├── views.py             # 视图函数
│   └── urls.py              # URL配置
├── manage.py
├── requirements.txt
└── README.md
```

## 开发说明

- 搜索功能支持小区名称、区域、关键词
- 数据源包括链家、房天下等房产网站
- 当前使用模拟数据，可接入真实API

## 许可证

MIT License

## 作者

oDoDd
