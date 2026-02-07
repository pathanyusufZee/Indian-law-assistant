import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter



# ===============================
# LOAD LAWS
# ===============================
print("Loading laws...")
with open("laws.txt", "r", encoding="utf-8") as f:
    laws_text = f.read()

# ===============================
# SPLIT TEXT
# ===============================
splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50
)
chunks = splitter.split_text(laws_text)

# ===============================
# EMBEDDINGS
# ===============================
print("Creating embeddings...")
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# ===============================
# VECTOR STORE
# ===============================
if os.path.exists("./chroma_db"):
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
else:
    vectorstore = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
# ===============================
# LLM (LOCAL LLAMA.CPP)

# ===============================
llm = ChatOpenAI(
    model="qwen1_5-1_8b-chat-q5_k_m.gguf",
    temperature=0.2,
    openai_api_base="http://127.0.0.1:8080/v1",
    openai_api_key="local"
)



# PROMPT

prompt = PromptTemplate(
    input_variables=["context", "query"],
    template="""
You are a legal assistant.
Answer ONLY using the context below.
If the answer is not present, say: "Not found in provided laws."

Context:
{context}

Question:
{query}
"""
)

# 🔥 LCEL CHAIN (MODERN)
chain = prompt | llm

print("⚖️ Law Assistant ready (type 'exit' to quit)")

# ===============================
# REPL LOOP
# ===============================
while True:
    query = input("You: ").strip()

    if query.lower() in ("exit", "quit"):
        print("Goodbye ⚖️")
        break

    docs = retriever.invoke(query)

    if not docs:
        print("Assistant: Not found in provided laws.")
    else:
        context = "\n\n".join(doc.page_content for doc in docs)

        response = chain.invoke(
            {
                "context": context,
                "query": query
            },
            config={"max_tokens": 300}
        )

        print(f"Assistant: {response.content}")