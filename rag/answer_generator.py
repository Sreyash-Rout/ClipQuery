from langchain_ollama import OllamaLLM
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from guardrails.rules import SYSTEM_RULES

def answer_query(query):
    embedding = OllamaEmbeddings(model="mxbai-embed-large")

    db = Chroma(
        persist_directory="db/transcript_db",
        embedding_function=embedding
    )

    docs = db.similarity_search(query, k=4)
    context = "\n".join([d.page_content for d in docs])

    llm = OllamaLLM(model="tinyllama")

    prompt = f"""
    {SYSTEM_RULES}

    Context:
    {context}

    Question:
    {query}
    """

    answer = llm.invoke(prompt)

    sources = list(set(
        (d.metadata["title"], d.metadata["url"]) for d in docs
    ))

    return answer, sources