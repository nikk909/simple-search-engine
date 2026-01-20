# 简单搜索引擎 (Simple Search Engine)

这是一个基于 FastAPI 的简单搜索引擎，支持网页爬取和全文搜索功能。

## 功能特性

- 🔍 **搜索功能**: 在已爬取的网页标题和内容中进行全文搜索
- 🕷️ **网页爬取**: 通过 URL 爬取网页并保存到数据库
- 💾 **SQLite 数据库**: 使用 SQLite 存储文档数据
- 🎨 **Web 界面**: 提供简洁的搜索和爬取界面

## 项目结构

```
classwork-search-engine/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI 主应用
│   ├── database.py      # 数据库配置
│   └── models.py        # 数据模型
├── templates/
│   ├── base.html
│   └── index.html       # 主页面模板
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── tests/               # 测试文件
├── requirements.txt     # Python 依赖
├── search.db           # SQLite 数据库文件
└── README.md
```

## 配置和安装

### 1. 安装 Python 依赖

确保已安装 Python 3.7+，然后安装依赖包：

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

数据库表会在首次运行时自动创建，但如果你想手动初始化，可以运行：

```python
from app.database import Base, engine
from app.models import Document

# 创建所有表
Base.metadata.create_all(bind=engine)
```

或者运行测试来初始化：

```bash
pytest tests/test_database.py
```

### 3. 运行应用

#### 方式一：直接运行 main.py

```bash
python -m app.main
```

#### 方式二：使用 uvicorn

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

应用启动后，访问：http://127.0.0.1:8000

## 使用方法

1. **搜索文档**: 在搜索框中输入关键词，点击 "Search" 按钮
2. **添加网页**: 在 "Add Page from URL" 表单中输入网页 URL，点击 "Add" 按钮爬取并保存网页

## 技术栈

- **FastAPI**: Web 框架
- **SQLAlchemy**: ORM 数据库操作
- **SQLite**: 轻量级数据库
- **BeautifulSoup4**: HTML 解析
- **Jinja2**: 模板引擎
- **Uvicorn**: ASGI 服务器

## 测试

运行所有测试：

```bash
pytest
```

运行特定测试：

```bash
pytest tests/test_search.py
pytest tests/test_crawl.py
pytest tests/test_database.py
```

## 注意事项

- 数据库文件 `search.db` 会自动创建在项目根目录
- 爬取功能使用简单的文本提取，可能不适用于所有网站
- 搜索功能使用 SQL LIKE 查询，性能可能不如专业搜索引擎
- 确保网络连接正常才能使用爬取功能

## 开发建议

- 可以添加更多搜索功能（如分页、排序等）
- 可以改进爬虫功能（支持更多网站、处理 JavaScript 渲染等）
- 可以添加索引优化搜索性能
- 可以添加用户认证和权限管理
