from langchain_community.agent_toolkits import create_sql_agent

from database import db
from llm import llm

agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="tool-calling",
    verbose=True,
)

def ask_database(question: str) -> str:
    response = agent_executor.invoke({"input": question})
    return response["output"]