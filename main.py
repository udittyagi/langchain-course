from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient()

@tool
def search_tool(query: str) -> dict:
    """
    Tool that searches over the internet
    Args:
        query: The query to search for
    return:
        The search result
    """
    print(f"Seraching for query {query}")
    return tavily.search(query=query)

llm = ChatOpenAI(model="gpt-5")
tools = [search_tool]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    response = agent.invoke({"messages": [HumanMessage(content="what is the weather in tokyo?")]})
    print(response)



if __name__ == "__main__":
    main()
