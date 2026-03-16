#!/usr/bin/env python
"""测试 Qdrant 云服务连接"""
import os
from dotenv import load_dotenv

# 先加载环境变量
load_dotenv(dotenv_path='/home/lyh/self_study/helloAgents/hello_agents/.env')

# 打印配置信息
print("=== Qdrant 配置信息 ===")
print(f"QDRANT_URL: {os.getenv('QDRANT_URL')}")
print(f"QDRANT_API_KEY: {'已设置' if os.getenv('QDRANT_API_KEY') else '未设置'}")
print(f"QDRANT_USE_CLOUD: {os.getenv('QDRANT_USE_CLOUD')}")
print(f"QDRANT_COLLECTION: {os.getenv('QDRANT_COLLECTION')}")
print()

# 测试连接
try:
    from qdrant_client import QdrantClient
    
    url = os.getenv('QDRANT_URL')
    api_key = os.getenv('QDRANT_API_KEY')
    
    if url and api_key:
        print(f"正在连接到 Qdrant 云服务: {url}")
        client = QdrantClient(url=url, api_key=api_key, timeout=30)
        
        # 测试连接
        collections = client.get_collections()
        print(f"✅ 连接成功！")
        print(f"现有集合: {[c.name for c in collections.collections]}")
    else:
        print("❌ 缺少 QDRANT_URL 或 QDRANT_API_KEY")
        
except Exception as e:
    print(f"❌ 连接失败: {e}")
