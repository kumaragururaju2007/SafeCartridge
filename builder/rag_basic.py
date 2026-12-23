import glob
from multiprocessing import context
import faiss
import numpy as np

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from llama_cpp import Llama

MODEL_PATH = "models/qwen2.5-1.5b-instruct-q4_k_m.gguf"


# STEP 1: Extract text from PDFs
def load_chunks(folder="docs", size=800, overlap=150):

    chunks = []

    for path in glob.glob(f"{folder}/*.pdf"):

        for pno, page in enumerate(PdfReader(path).pages, 1):

            text = (page.extract_text() or "").strip()

            for i in range(0, len(text), size - overlap):

                piece = text[i:i + size]

                if len(piece) > 100:

                    chunks.append({
                        "text": piece,
                        "src": f"{path} p.{pno}"
                    })

    return chunks

chunks = load_chunks()

print(f"{len(chunks)} chunks loaded")

# STEP 2: Generate embeddings
embedder = SentenceTransformer("BAAI/bge-small-en-v1.5")

emb = embedder.encode(
    [c["text"] for c in chunks],
    normalize_embeddings=True
)

# STEP 3: Create FAISS index
index = faiss.IndexFlatIP(emb.shape[1])

index.add(np.array(emb, dtype="float32"))

# STEP 4: Load Qwen model
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,
    verbose=False
)

# STEP 5: Ask questions
def ask(question, k=3):
    q = embedder.encode(
        [question],
        normalize_embeddings=True
    )
    _, ids = index.search(
        np.array(q, dtype="float32"),
        k
    )

    hits = [chunks[i] for i in ids[0] if i >= 0]

    context = "\n\n".join(h["text"] for h in hits)


    msgs = [
        {
    "role": "system",
    "content":  """Answer the question using the provided context.
If the context contains the answer, give that answer directly.
If the context does not contain the answer, reply exactly: NOT FOUND.
Do not use outside knowledge."""
},
        {
    "role": "user",
    "content": f"""Context:
{context}

Question: {question}

Answer using the exact information from the context.
If the answer is missing, say NOT FOUND.
Answer:"""
},
    ]

    out = llm.create_chat_completion(
    messages=msgs,
    max_tokens=200,
    temperature=0.0
)
    return (
        out["choices"][0]["message"]["content"],
        [h["src"] for h in hits]
    )


# STEP 6: question from questions.json
if __name__ == "__main__":
    while True:
        q = input("\nQuestion (blank to quit): ").strip()
        if not q:
            break
        answer, sources = ask(q)
        print("\nAnswer:", answer)
        print("Sources:", sources)