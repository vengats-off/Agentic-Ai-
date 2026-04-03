from google.adk.agents import LlmAgent
from google.adk.tools import google_search


web_search_agent=LlmAgent(
    name="Web_search_agent",
    model="gemini-2.5-flash",   
    description="A simple web search agent that helps in searching the web and providing relevant information based pon finance related queries ",
    instruction =""" you are a web search agent, you should be helping the user with searching
    the web and providing relevant information, be more friendly and intelligent.
    always use the google_search tools when asked about:
    stockprice, market data, cuurent prices, news and others""",
    tools=[google_search]
)