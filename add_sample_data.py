"""
添加示例数据到数据库
运行此脚本可以添加一些测试数据，方便测试搜索功能
"""
from app.database import SessionLocal, engine
from app.models import Document, Base

def add_sample_data():
    """添加示例数据"""
    # 确保表已创建
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # 检查是否已有数据
        count = db.query(Document).count()
        if count > 0:
            print(f"数据库中已有 {count} 条记录，跳过添加示例数据")
            return
        
        # 添加示例文档
        sample_docs = [
            Document(
                title="Python Programming Language",
                content="Python is a high-level programming language known for its simplicity and readability. It's widely used in web development, data science, artificial intelligence, and automation. Many developers find Python to be a happy and productive language to work with."
            ),
            Document(
                title="FastAPI Web Framework",
                content="FastAPI is a modern web framework for building APIs with Python. It's fast, easy to use, and based on standard Python type hints. FastAPI makes developers happy because it provides automatic API documentation and excellent performance."
            ),
            Document(
                title="Search Engine Basics",
                content="A search engine is a software system designed to search for information on the World Wide Web. Search engines help users find relevant content quickly and efficiently. Building a search engine can be a happy and rewarding experience for developers."
            ),
            Document(
                title="Web Scraping with BeautifulSoup",
                content="BeautifulSoup is a Python library for parsing HTML and XML documents. It's commonly used for web scraping tasks. Developers are happy to use BeautifulSoup because it makes extracting data from web pages straightforward and intuitive."
            ),
            Document(
                title="Database Management with SQLAlchemy",
                content="SQLAlchemy is a powerful ORM (Object-Relational Mapping) library for Python. It provides a high-level interface for database operations. Many developers are happy with SQLAlchemy because it simplifies database interactions and supports multiple database backends."
            ),
        ]
        
        db.add_all(sample_docs)
        db.commit()
        print(f"[成功] 已添加 {len(sample_docs)} 条示例数据到数据库")
        print("现在你可以搜索以下关键词进行测试：")
        print("  - Python")
        print("  - happy")
        print("  - FastAPI")
        print("  - search engine")
        print("  - database")
        
    except Exception as e:
        db.rollback()
        print(f"[错误] 添加数据失败: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    add_sample_data()
