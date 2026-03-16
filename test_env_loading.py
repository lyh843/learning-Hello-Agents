#!/usr/bin/env python
"""测试环境变量加载"""
import os
from dotenv import load_dotenv

# 加载环境变量
env_path = '/home/lyh/self_study/helloAgents/hello_agents/.env'
load_dotenv(dotenv_path=env_path)

print("=== 环境变量检查 ===")
print(f"NEO4J_URI: {os.getenv('NEO4J_URI')}")
print(f"NEO4J_USERNAME: {os.getenv('NEO4J_USERNAME')}")
print(f"NEO4J_PASSWORD: {'已设置' if os.getenv('NEO4J_PASSWORD') else '未设置'}")
print(f"NEO4J_DATABASE: {os.getenv('NEO4J_DATABASE')}")
print()
print(f"QDRANT_URL: {os.getenv('QDRANT_URL')}")
print(f"QDRANT_API_KEY: {'已设置' if os.getenv('QDRANT_API_KEY') else '未设置'}")
