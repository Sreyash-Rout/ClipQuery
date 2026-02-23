# 🎥 ClipQuery — YouTube RAG Assistant

Ask natural-language questions about any YouTube channel's content and get AI-generated answers grounded in actual video transcripts.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-orange)

## ✨ Features

- **Channel-wide search** — Fetches all videos from a YouTube channel via `yt-dlp`
- **Smart transcript extraction** — Uses YouTube's API with Whisper fallback for unavailable transcripts
- **Semantic retrieval** — Embeds video metadata and transcript chunks into ChromaDB for similarity search
- **Local LLM answers** — Generates answers using Ollama (TinyLlama) with source attribution
- **Guardrails** — Configurable system rules to control LLM behavior
- **Caching** — Transcripts are cached locally; duplicate chunks are skipped on repeat queries

## 🏗️ Architecture

```
ClipQuery/
├── app_streamlit.py          # Streamlit web UI
├── ingest/
│   ├── fetch_channel_videos.py   # Fetches video list from YouTube channel
│   └── store_metadata.py         # Stores video metadata in ChromaDB
├── rag/
│   ├── transcript_loader.py      # Loads & caches transcripts (YouTube API + Whisper)
│   ├── chunker.py                # Splits transcripts into chunks
│   ├── store_transcripts.py      # Stores transcript chunks in ChromaDB
│   ├── metadata_retriever.py     # Retrieves top relevant videos by query
│   └── answer_generator.py       # Generates answers using Ollama LLM
├── guardrails/
│   └── rules.py                  # System prompt rules for the LLM
├── requirements.txt
└── README.md
```

## ⚙️ Prerequisites

- **Python 3.10+**
- **[Ollama](https://ollama.com/)** installed and running locally
- **FFmpeg** installed (for Whisper audio fallback)
- **Node.js** (required by `yt-dlp` for some extractors)

### Pull required Ollama models

```bash
ollama pull mxbai-embed-large
ollama pull tinyllama
```

## 🚀 Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/ClipQuery.git
   cd ClipQuery
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux/Mac
   .\venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app_streamlit.py
   ```

## 📖 Usage

1. Enter a YouTube channel handle (e.g., `@krishnaik06`)
2. Type your question (e.g., *"What is a vector database?"*)
3. Click **Run RAG Pipeline**
4. Get an AI-generated answer with source video links

## 🔧 How It Works

1. **Fetch** — Retrieves all video metadata from the channel
2. **Index metadata** — Embeds titles + descriptions into ChromaDB for semantic search
3. **Find relevant videos** — Retrieves top-3 videos matching your query
4. **Load transcripts** — Fetches transcripts (cached locally for speed)
5. **Chunk & embed** — Splits transcripts into 500-char chunks and stores in ChromaDB
6. **Generate answer** — Retrieves top-4 relevant chunks and prompts the LLM with context

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
