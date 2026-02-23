from ingest.fetch_channel_videos import fetch_videos
from ingest.store_metadata import store_metadata

from rag.metadata_retriever import get_top_videos
from rag.transcript_loader import load_transcript
from rag.chunker import chunk_text
from rag.store_transcripts import store_transcripts
from rag.answer_generator import answer_query


def main():
    channel_url = input("Enter YouTube channel videos URL: ")
    query = input("Ask your question: ")

    print("\n📥 Fetching videos...")
    videos = fetch_videos(channel_url)

    print("🗄 Storing metadata...")
    store_metadata(videos)

    print("🔍 Finding relevant videos...")
    top_videos = get_top_videos(query)

    print("🎧 Loading transcripts...")
    for v in top_videos:
        transcript = load_transcript(v["video_id"])
        chunks = chunk_text(transcript)
        store_transcripts(chunks, v)

    print("🤖 Generating answer...\n")
    answer, sources = answer_query(query)

    print("Answer:\n")
    print(answer)

    print("\nSources:")
    for title, url in sources:
        print(f"- {title}: {url}")


if __name__ == "__main__":
    main()




# import streamlit as st

# st.title("📺 YouTube Channel RAG")

# channel = st.text_input("YouTube Channel Name")
# query = st.text_area("Ask a question")

# run = st.button("Search")





# from ingest.fetch_channel_videos import fetch_videos
# from ingest.store_metadata import store_metadata
# from rag.metadata_retriever import get_top_videos
# from rag.transcript_loader import load_transcript
# from rag.chunker import chunk_text
# from rag.answer_generator import answer_query

# channel_url = input("Enter channel URL: ")
# query = input("Ask question: ")

# videos = fetch_videos(channel_url)
# store_metadata(videos)

# top_videos = get_top_videos(query)

# for v in top_videos:
#     transcript = load_transcript(v["video_id"])
#     chunks = chunk_text(transcript)

#     # from rag.store_transcripts import store_transcripts
#     # store_transcripts(chunks, v)

# answer, sources = answer_query(query)

# print("\nAnswer:\n", answer)
# print("\nSources:")
# for title, url in sources:
#     print(f"- {title}: {url}")