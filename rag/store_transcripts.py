from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings


def store_transcripts(chunks, video_meta):
    embedding = OllamaEmbeddings(model="mxbai-embed-large")

    db = Chroma(
        persist_directory="db/transcript_db",
        embedding_function=embedding
    )

    # Check if chunks for this video already exist
    first_chunk_id = f"{video_meta['video_id']}_chunk_0"
    existing = db.get(ids=[first_chunk_id])
    if existing and existing["ids"]:
        print(f"⏭️ Chunks already stored for '{video_meta['title']}', skipping.")
        return

    # Create stable unique IDs per chunk
    ids = [
        f"{video_meta['video_id']}_chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "title": video_meta["title"],
            "url": video_meta["url"],
            "video_id": video_meta["video_id"]
        }
        for _ in chunks
    ]

    db.add_texts(
        texts=chunks,
        metadatas=metadatas,
        ids=ids
    )

    print(f"✅ Stored {len(chunks)} chunks for {video_meta['title']}")