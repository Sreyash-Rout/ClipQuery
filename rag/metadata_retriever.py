from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

# query = "What are Agents?"

def get_top_videos(query):
    embedding = OllamaEmbeddings(model="mxbai-embed-large")

    db = Chroma(
        persist_directory="db/metadata_db",
        # persist_directory="../ingest/db/metadata_db",
        embedding_function=embedding
    )

    results = db.similarity_search(query, k=3)
    # python_results = [r.metadata for r in results]
    # print(python_results)
    return [r.metadata for r in results]

# get_top_videos(query)