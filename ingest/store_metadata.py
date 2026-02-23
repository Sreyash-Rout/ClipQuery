from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
import json

def store_metadata(videos):
    # with open("dummy.json", "r", encoding="utf-8") as f:
    #     videos = json.load(f)
    # print(len(videos))
    embedding = OllamaEmbeddings(model="mxbai-embed-large")

    docs = []
    metadatas = []
    ids = []

    for v in videos:
        # print("metadata - ", v)
        title = v.get("title") or ""
        desc = v.get("description") or ""

        docs.append(f"{title} {desc}")
        metadatas.append(v)
        ids.append(v["video_id"])

    if not docs:
        print("❌ No documents to store")
        return

    db = Chroma(
        persist_directory="db/metadata_db",
        embedding_function=embedding
    )

    db.add_texts(
        texts=docs,
        metadatas=metadatas,
        ids=ids
    )

    print(f"✅ Stored/updated metadata for {len(docs)} videos")

# store_metadata()