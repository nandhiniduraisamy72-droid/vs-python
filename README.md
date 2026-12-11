# 📚 Document Q&A Assistant

An AI-powered Document Question Answering application that allows users to upload PDF documents and ask questions in natural language. The application uses **Retrieval-Augmented Generation (RAG)** with Sentence Transformers and Google Gemini API to generate answers based on the uploaded document.

## 🚀 Features

- 📄 **PDF Upload:** Upload PDF documents directly.
- 📝 **Text Extraction:** Extract text from PDF pages using PyPDF.
- ✂️ **Text Chunking:** Split document content into smaller chunks.
- 🧠 **Semantic Search:** Find relevant document content using Sentence Transformers.
- 🔍 **Similarity Matching:** Retrieve relevant text chunks using Cosine Similarity.
- 🤖 **AI-Powered Answers:** Generate answers using Google Gemini API.
- 💬 **Natural Language Questions:** Ask questions in simple English.
- ⚡ **Interactive UI:** Simple and user-friendly Streamlit interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application |
| PyPDF | PDF Text Extraction |
| Sentence Transformers | Text Embeddings |
| Scikit-learn | Cosine Similarity |
| Google Gemini API | AI Answer Generation |

## 🏗️ How It Works

The application follows a Retrieval-Augmented Generation (RAG) workflow.

1. User uploads a PDF document.
2. PyPDF extracts text from the document.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers converts text chunks into embeddings.
5. User enters a question.
6. Cosine Similarity identifies relevant document chunks.
7. Relevant content is passed to the Gemini API.
8. Gemini generates an answer based on the retrieved content.
9. The answer is displayed in the Streamlit application.

## 📂 Project Structure

```text
DocumentQA/
│
├── app.py
├── requirements.txt
├── README.md
│
└── .streamlit/
    └── secrets.toml
```

**Note:** The `secrets.toml` file contains your private API key and must NOT be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DocumentQA.git
```

### 2. Navigate to the Project Folder

```bash
cd DocumentQA
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a folder named `.streamlit` and inside it create a file named `secrets.toml`.

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Get your API key from Google AI Studio:

https://aistudio.google.com/apikey

Never share or upload your actual API key.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 📦 Requirements

Create a `requirements.txt` file with:

```text
streamlit
pypdf
sentence-transformers
scikit-learn
google-genai
```

## 🔐 Security

- API keys are stored separately using Streamlit secrets.
- Never commit `secrets.toml` to GitHub.
- Add `.streamlit/secrets.toml` to `.gitignore`.

## 🎯 Project Objective

The main objective of this project is to make information extraction from PDF documents easier using Artificial Intelligence.

Instead of manually reading lengthy documents, users can upload a PDF and ask questions to receive relevant answers quickly.

## 🔮 Future Enhancements

- Support for multiple PDF uploads.
- Chat history and conversation memory.
- Improved retrieval accuracy.
- Support for additional document formats.
- Better answer evaluation.
- Download answers as PDF.

## 👩‍💻 Author

Nandhini D

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/nandhiniduraisamy72-droid

LinkedIn: https://linkedin.com/in/nandhini-d-42932b353

---

⭐ If you find this project useful, consider giving it a star!
