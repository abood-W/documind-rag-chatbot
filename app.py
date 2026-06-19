import os
import re
import gradio as gr
import chromadb
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer
from langchain_mistralai.chat_models import ChatMistralAI
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ─── 1. Setup ───────────────────────────────────────────────
api_key = os.environ.get('MISTRAL_API_KEY')

llm = ChatMistralAI(
    model="mistral-small-latest",
    api_key=api_key,
    temperature=0.2
)

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
chroma_client = chromadb.Client()
collection = None

# ─── 2. Text Processing ─────────────────────────────────────
def load_pdf(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)
    return text.strip()

def process_document(pdf_path):
    global collection

    # Load & clean
    raw_text = load_pdf(pdf_path)
    cleaned_text = clean_text(raw_text)

    # Chunk
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_text(cleaned_text)

    # Embed & store
    collection = chroma_client.get_or_create_collection(name="uploaded_doc")
    embeddings = embedding_model.encode(chunks).tolist()
    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=[str(i) for i in range(len(chunks))]
    )

    return f"✅ Document processed! {len(chunks)} chunks indexed. You can now ask questions."

# ─── 3. RAG ─────────────────────────────────────────────────
prompt_template = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful assistant. Use ONLY the context below to answer the question.
If the answer is not in the context, say "I don't know based on the provided document."

Context:
{context}

Question:
{question}

Answer:
"""
)

def search(query, n_results=3):
    query_embedding = embedding_model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    return results['documents'][0]

def rag_answer(question):
    if collection is None:
        return "⚠️ Please upload a document first.", []
    relevant_chunks = search(question)
    context = "\n\n".join(relevant_chunks)
    prompt = prompt_template.format(context=context, question=question)
    response = llm.invoke(prompt)
    return response.content

# ─── 4. Gradio UI ────────────────────────────────────────────
def upload_and_process(file):
    return process_document(file.name)

def chat(user_message, chat_history):
    if not user_message.strip():
        return "", chat_history
    answer = rag_answer(user_message)
    chat_history = chat_history or []
    chat_history.append({"role": "user", "content": user_message})
    chat_history.append({"role": "assistant", "content": answer})
    return "", chat_history
    
with gr.Blocks(title="Document Q&A Assistant") as demo:
    gr.Markdown("## 📄 Smart Document Q&A Assistant")
    gr.Markdown("Upload a PDF document, then ask questions about it.")

    with gr.Row():
        file_input = gr.File(label="Upload PDF", file_types=[".pdf"])
        upload_status = gr.Textbox(label="Status", interactive=False)

    file_input.change(upload_and_process, inputs=file_input, outputs=upload_status)

    chatbot = gr.Chatbot(height=400)
    msg = gr.Textbox(placeholder="Ask a question about your document...", label="Your Question")
    clear = gr.Button("Clear Chat")

    msg.submit(chat, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: [], None, chatbot)

demo.launch()