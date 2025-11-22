import os
import asyncio
from dotenv import load_dotenv

from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.reader.text_reader import TextReader
from agno.knowledge.reader.csv_reader import CSVReader
from agno.knowledge.reader.website_reader import WebsiteReader
from agno.knowledge.reader.firecrawl_reader import FirecrawlReader
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.chunking.agentic import AgenticChunking

load_dotenv()

async def load_content():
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
    
    # PDF
    print("Loading PDF...")
    await knowledge.add_content_async(
        path="ICS AIchatbot.pdf",
        reader=PDFReader(chunk=True, chunking_strategy=AgenticChunking())
    )
    
    # Text file
    print("Loading text file...")
    await knowledge.add_content_async(
        path="your_file.txt",
        reader=TextReader(chunk=True)
    )
    
    # CSV file
    print("Loading CSV...")
    await knowledge.add_content_async(
        path="your_data.csv",
        reader=CSVReader(chunk=True)
    )
    
    # Website
    print("Loading website...")
    await knowledge.add_content_async(
        url="https://example.com",
        reader=WebsiteReader(max_depth=3, max_links=10)
    )
    
    # Firecrawl (requires API key)
    print("Loading with Firecrawl...")
    await knowledge.add_content_async(
        url="https://github.com/agno-agi/agno",
        reader=FirecrawlReader(
            api_key=os.getenv("FIRECRAWL_API_KEY"),
            mode="scrape",
            chunk=True,
            params={"formats": ["markdown"]}
        )
    )
    
    print("All content loaded successfully!")

if __name__ == "__main__":
    asyncio.run(load_content())