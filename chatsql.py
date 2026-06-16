import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_sql_agent
from langchain.agents.agent_toolkits import SQLDatabaseToolkit

# Load environment variables
load_dotenv()
DB_PATH = os.getenv("DB_PATH")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Database
db = SQLDatabase.from_uri(f"sqlite:///{DB_PATH}")

# Gemini LLM (pass API key explicitly)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # use a valid model from your list
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)

# Toolkit
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# Agent
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True
)

# Example query
result = agent_executor.run("Show me total revenue grouped by country")
print("AI Answer:", result)
