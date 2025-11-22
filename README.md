# Agno Native

A Python-based AI assistant implementation using the Agno framework with knowledge management capabilities and multiple content readers.

## Features

- **AI Assistant**: GPT-4o powered conversational agent
- **Knowledge Management**: ChromaDB vector database for document storage and retrieval
- **Multiple Content Readers**: Support for PDF, text, CSV, websites, and Firecrawl
- **Persistent Storage**: SQLite database for conversation history and user memories
- **Async Operations**: Asynchronous content loading for better performance


## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your API keys:
```env
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
```

## Usage

### Running the AI Assistant

```bash
python agent.py
```

This starts an interactive CLI chat with the AI assistant that can search through your loaded knowledge base.

### Loading Content

```bash
python load_pdf.py
```

This script demonstrates how to load various types of content into the knowledge base:

- **PDF files**: `ICS AIchatbot.pdf`
- **Text files**: `your_file.txt`
- **CSV files**: `your_data.csv`
- **Websites**: Any URL with configurable depth and link limits
- **Firecrawl**: Advanced web scraping with markdown formatting

## Project Structure

```
Agno_Native/
├── agent.py           # Main AI assistant application
├── load_pdf.py        # Content loading utilities
├── requirements.txt   # Python dependencies
├── .env              # Environment variables (create this)
└── README.md         # This file
```

## Configuration

### Agent Configuration
- **Model**: GPT-4o
- **Database**: SQLite (`agno.db`)
- **Vector DB**: ChromaDB (`tmp/chromadb`)
- **Features**: Knowledge search, user memories, markdown support

### Content Loading Options
- **PDF Reader**: Supports agentic chunking strategy
- **Website Reader**: Configurable max depth (3) and links (10)
- **Firecrawl Reader**: Markdown format extraction
- **Text/CSV Readers**: Basic chunking support



## Getting Started

1. Set up your environment variables
2. Run `python load_pdf.py` to load sample content
3. Run `python agent.py` to start chatting with your AI assistant
4. The assistant will search through your loaded knowledge base to answer questions

## Notes

- The ChromaDB database is stored in `tmp/chromadb`
- Conversation history is saved in `agno.db`
- Update file paths in `load_pdf.py` to match your actual files
- Firecrawl integration requires a valid API key for web scraping
