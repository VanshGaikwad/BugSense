from typing import TypedDict, List, Dict
from langchain_openai import AzureChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

class BugsenseState (TypedDict):
    """State that goes through node of our graph"""
    code:str
    initial_analysis: str
    issues: List[str]
    final_report: str


class SimpleCodeReviewAgent:
    # brain of project
    def __init__(self):
        self.llm = AzureChatOpenAI(
            azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key = os.getenv("AZURE_OPENAI_API_KEY"),   
            api_version = os.getenv("AZURE_OPENAI_API_VERSION","2024-8-01-preview"),
            deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME","gpt-40"),
            temperature = 0.3
        )

        # method 
        def analysis_agent(self,state : BugsenseState) -> Dict:
            """Step1: analyse the code"""
            prompt: f"""Analyse the code briefly:
                {state['code']}
                Focus on : purpose, structure and concerns.
            """
            response= self.llm.invoke(prompt)
            return {"initial_analysis" : response.content}
