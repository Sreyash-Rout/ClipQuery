import streamlit as st

from ingest.fetch_channel_videos import fetch_videos
from ingest.store_metadata import store_metadata

from rag.metadata_retriever import get_top_videos
from rag.transcript_loader import load_transcript
from rag.chunker import chunk_text
from rag.store_transcripts import store_transcripts
from rag.answer_generator import answer_query


st.set_page_config(page_title="ClipQuery", layout="wide")

st.title("🎥 ClipQuery — YouTube RAG Assistant")

channel_url = st.text_input(
    "Enter YouTube Channel Videos URL",
    placeholder="@channel"
)

query = st.text_input(
    "Ask your question",
    placeholder="What is vector database?"
)

if st.button("Run RAG Pipeline"):

    if not channel_url or not query:
        st.warning("Please enter both channel URL and question.")
    else:
        with st.spinner("Fetching videos..."):
            videos = fetch_videos(channel_url)

        with st.spinner("Storing metadata..."):
            store_metadata(videos)

        with st.spinner("Finding relevant videos..."):
            top_videos = get_top_videos(query)

        with st.spinner("Loading transcripts and chunking..."):
            for v in top_videos:
                transcript = load_transcript(v["video_id"])
                chunks = chunk_text(transcript)
                store_transcripts(chunks, v)

        with st.spinner("Generating answer..."):
            answer, sources = answer_query(query)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Sources")
        for title, url in sources:
            st.markdown(f"- [{title}]({url})")