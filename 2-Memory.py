from agno.models.groq import Groq
from agno.agent import Agent
from dotenv import load_dotenv
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.memory import Memory
from agno.memory.v2.db.sqlite import SqliteMemoryDb

load_dotenv()

storage = SqliteStorage(db_file="./database/agent.db",table_name="agent_sessions")
memory = Memory(
    db=SqliteMemoryDb(db_file="./database/memory.db", table_name="agent_memory"),
    model=Groq(id="deepseek-r1-distill-llama-70b"),
)

agent = Agent(
    session_id="s_1",
    user_id="u_1",
    model=Groq(id="deepseek-r1-distill-llama-70b"),
    markdown=True,
    add_history_to_messages=True,
    storage=storage,
    memory=memory,
    enable_agentic_memory=True
)

agent.print_response("My name is Abdullah", stream=True)
agent.print_response("What is my name?", stream=True)