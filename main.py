from dotenv import load_dotenv

load_dotenv()
from langchain import hub
from langchain.agents.react.agent import create_react_agent
from langchain.agents import AgentExecutor
from langchain_openai import OpenAI
from langchain_tavily import TavilySearch


tools = [TavilySearch()]

llm = OpenAI(model='gpt-4o-mini')
react_prompt = hub.pull('hwchase17/react')
agent = create_react_agent(llm=llm, tools=tools,prompt=react_prompt)
agent_executor = AgentExecutor(agent=agent,tools=tools,verbose=True)
chain = agent_executor


def main():
    result = chain.invoke(
        input={
            "input": "search for 3 job postings for a python developer using fast API in the Lahore,"
                     "pakistan  area on linkedin in last 24 hours and list their details",
        }
    )
    print(result)


if __name__ == "__main__":
    main()