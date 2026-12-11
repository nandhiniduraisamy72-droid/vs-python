
import streamlit as st
import io
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from google import genai

st.set_page_config(
    page_title="Document AI",
    page_icon="📚"
)

st.title("📚 Document Q&A Assistant")
st.write("Upload your PDF and ask questions!")

# Load embedding model
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


# Connect Gemini API
@st.cache_resource
def load_gemini():
    return genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )


# Upload PDF
uploaded_file = st.file_uploader(
    "📄 Upload your PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(
        io.BytesIO(uploaded_file.getvalue())
    )

    chunks = []

    # Extract text and create overlapping chunks
    for page_number, page in enumerate(reader.pages):

        words = (page.extract_text() or "").split()

        for i in range(0, len(words), 120):

            chunk = " ".join(words[i:i + 150])

            if chunk.strip():
                chunks.append({
                    "text": chunk,
                    "page": page_number + 1
                })

    if chunks:

        st.success("PDF uploaded successfully!")

        with st.spinner("Loading AI models..."):
            model = load_model()
            client = load_gemini()

        # Create document embeddings
        texts = [chunk["text"] for chunk in chunks]
        embeddings = model.encode(texts)

        st.subheader("💬 Ask Your Document")

        question = st.text_input(
            "Enter your question:"
        )

        if st.button("🤖 Ask AI"):

            if question.strip():

                try:

                    with st.spinner("Finding the answer..."):

                        # Convert question into embedding
                        question_embedding = model.encode(
                            [question]
                        )

                        # Calculate similarity
                        scores = cosine_similarity(
                            question_embedding,
                            embeddings
                        )[0]

                        # Retrieve top 8 relevant chunks
                        top_indices = scores.argsort()[-8:][::-1]

                        context = ""

                        for index in top_indices:
                            context += (
                                "\n"
                                + chunks[index]["text"]
                                + "\n"
                            )

                        # Gemini prompt
                        prompt = f"""
You are an accurate document question-answering assistant.

Answer the user's question using ONLY the
provided document context.

IMPORTANT RULES:

1. Understand the exact question.
2. Give a direct and complete answer.
3. Do not copy large paragraphs from the document.
4. If asked for names, provide the names as a list.
5. If asked for a story moral, explain the lesson clearly.
6. If asked for characters, identify the characters
   mentioned in the context.
7. Use simple English.
8. Do not use outside knowledge.
9. Do not invent information.
10. If the context does not contain enough information,
    clearly say that the answer is not available
    in the retrieved document content.
11. Do not display page numbers or source citations.
12. Do not repeat the question.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Return only the answer.
"""

                        # Generate answer using Gemini API
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt
                        )

                    # Display answer only
                    st.subheader("🤖 AI Answer")

                    if response.text:
                        st.write(response.text)
                    else:
                        st.warning("No answer was generated.")

                except Exception as e:
                    st.error(f"Error: {e}")

            else:
                st.warning("Please enter your question.")

    else:
        st.warning("No readable text found in this PDF.")
