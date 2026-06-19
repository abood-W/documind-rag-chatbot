# 📄 Smart Document Q&A Assistant

A RAG-powered chatbot that lets you upload any PDF document and ask questions about it in natural language. Built with LangChain, Mistral AI, ChromaDB, and Gradio.

🚀 **Live Demo**: [Abd-Al-Majeed/chatBot_app on HuggingFace Spaces](https://huggingface.co/spaces/Abd-Al-Majeed/chatBot_app)

---

## 🧠 How It Works

```
User uploads PDF
      ↓
Text extracted & cleaned
      ↓
Split into chunks (500 chars, 50 overlap)
      ↓
Embedded with sentence-transformers
      ↓
Stored in ChromaDB vector store
      ↓
User asks a question
      ↓
Semantic search retrieves top 3 relevant chunks
      ↓
Mistral LLM generates a grounded answer
      ↓
Answer displayed in Gradio chatbot UI
```

---

## 🏗️ Architecture

| Layer | Technology |
|---|---|
| Document Loading | PyMuPDF (fitz) |
| Data Cleaning | Python + Regex |
| Text Chunking | LangChain `RecursiveCharacterTextSplitter` |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector Store | ChromaDB (in-memory) |
| LLM | Mistral AI (`mistral-small-latest`) |
| Orchestration | LangChain |
| UI | Gradio |
| Deployment | HuggingFace Spaces |

---

## ✨ Features

- Upload any PDF document through the UI
- Real-time document processing and indexing
- Semantic search over document content
- Grounded answers — the model only answers from your document
- If the answer isn't in the document, it says so (no hallucination)
- Clean conversational chat interface

n the notebook in Colab, add your `MISTRAL_API_KEY` to Colab secrets, and run all cells.

---

## 📦 Requirements

```
langchain
langchain-mistralai
langchain-community
langchain-core
langchain-text-splitters
sentence-transformers
chromadb
gradio
PyMuPDF
```

---

## 📁 Project Structure

```
├── app.py              # Main application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 💡 Usage

1. Open the app
2. Upload a PDF file using the upload button
3. Wait for the document to be processed (you'll see "✅ Document processed! X chunks indexed")
4. Type your question in the chat box and press Enter
5. The assistant will answer based only on the content of your document

---

## 🛠️ Development

This project was built and prototyped in **Google Colab** using:
- Mistral's free API tier
- In-memory ChromaDB (resets on session restart)
- Gradio's `share=True` for quick testing

---

## 🔮 Future Improvements

- [ ] Conversation memory across turns
- [ ] Support for multiple PDF uploads
- [ ] Source chunk highlighting in answers
- [ ] TensorFlow document type classifier
- [ ] Persistent vector store (saved to disk)

---

## 👤 Author

**Abd Al-Majeed**  
AI & Data Science enthusiast building end-to-end ML projects.

---

## 📄 License

MIT License
