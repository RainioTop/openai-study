from base_tool import tools
from base_client import get_langchain_llm
from langchain_classic.agents import initialize_agent, AgentType

llm = get_langchain_llm("mimo-v2-flash")

# 初始化 Agent
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.SELF_ASK_WITH_SEARCH,
    verbose=True
)

# 运行
result = agent.invoke("2024年欧洲杯冠军所在国家的首都是哪里？")
print(result)
