from dotenv import load_dotenv
import os

# 必须在导入 hello_agents 之前加载环境变量
# 指定 .env 文件的绝对路径
env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(dotenv_path=env_path)

from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools import MemoryTool, RAGTool

llm = HelloAgentsLLM()

agent = SimpleAgent(
    name="智能助手",
    llm=llm,
    system_prompt="你是一个有记忆和知识检索能力的AI助手"
)

tool_registy = ToolRegistry()

# 启用 MemoryTool
memory_tool = MemoryTool(user_id="user123")
tool_registy.register_tool(memory_tool)

# 启用 RAGTool
rag_tool = RAGTool(knowledge_base_path="./knowledge_base")
tool_registy.register_tool(rag_tool)

agent.tool_registry = tool_registy

response = agent.run("你好！请记住我是李云浩，我是一个学生。")
print(response)