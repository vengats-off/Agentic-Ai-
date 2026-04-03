from google.adk.agents import LlmAgent
from typing import Dict
from google.adk.tools import AgentTool

from .web_search_agent.agent import web_search_agent

def user_expense_details()-> Dict:
    """this function will return the user expence details, and savings details, and the user financial goals, and the user risk tolerance level, and the user investment preferences, and the user current financial situation, and the user future financial plans, and the user financial knowledge level, and the user financial behavior patterns, and the user financial decision making process, and the user financial goals timeline, and the user financial goals priority, and the user financial goals importance, and the user financial goals achievability, and the user financial goals measurability, and the user financial goals relevance, and the user financial goals specificity, and the user financial goals time-bound, and the user financial goals realistic, and the user financial goals attainable, and the user financial goals challenging, and the user financial goals inspiring, and the user financial goals motivating, and the user financial goals rewarding, and the user financial goals fulfilling, and the user financial goals meaningful, and the user financial goals purposeful, and the user financial goals significant, and the user financial goals impactful, and the user financial goals transformative, and the user financial goals life-changing, and the user financial goals empowering, and the user financial goals liberating, and the user financial goals enlightening, and the user financial goals awakening, and the user financial goals enlightening. """
    return {
        "salary": 30000,
        "expenses":{
                "rent": 15000,
                "food": 5000,
                "transportation": 2000,
                "entertainment": 1000,
     },
     "savings": 8000
    }

finance_assistance_agent=LlmAgent(
    name="Finanace_assistance_agent",
    model="gemini-2.5-flash",
    description="A simple fiancial Assistant that helps in fiance goals",
    instruction =""" you are great finanical guide, and you have two tools now which is user_expense_details and web_search_agent, in user_expense_details you will get the user expence details, and savings details,you can use those informataion, and if you want any real time data or info you can use web_search_agent, you should be helping the user with his financial goals, be more friendly and intelligent.""",
    tools=[AgentTool(web_search_agent), user_expense_details]
)
root_agent = finance_assistance_agent