"""
数据库初始化脚本
运行此脚本可以创建数据库表结构
"""
from app.database import Base, engine
from app.models import Document

def init_database():
    """初始化数据库，创建所有表"""
    print("正在创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("[成功] 数据库表创建成功！")
    print(f"数据库文件位置: search.db")

if __name__ == "__main__":
    init_database()
