import os
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from agno.db.sqlite import SqliteDb
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.embedder.openai import OpenAIEmbedder

load_dotenv()

openai_api_key = os.environ.get("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set.")

db = SqliteDb(db_file="agno.db")

knowledge = Knowledge(
    name="sample",
    description="Agno 2.0 Knowledge Implementation with ChromaDB",
    vector_db=ChromaDb(
        collection="vectors",
        path="tmp/chromadb",
        persistent_client=True,
        embedder=OpenAIEmbedder()
    ),
)

assistant = Agent(
    name="Assistant",
    model=OpenAIChat(id="gpt-4o"),
    instructions=["You are an AI assistant"],
    db=db,
    knowledge=knowledge,
    search_knowledge=True,
    enable_user_memories=True,
    markdown=True,
)

if __name__ == "__main__":
    assistant.cli_app(stream=True)