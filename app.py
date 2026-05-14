import streamlit as st
import os
from PIL import Image

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Diabetes Nutrition Assistant",
    page_icon="🩺",
    layout="centered"
)

# ---------------------------------------------------
# API KEY
# ---------------------------------------------------
if "GOOGLE_API_KEY" in st.secrets:
    os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
else:
    st.error("Please add GOOGLE_API_KEY in secrets.toml")
    st.stop()

# ---------------------------------------------------
# IMPORTS
# ---------------------------------------------------
from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI

# ---------------------------------------------------
# PATHS
# ---------------------------------------------------
PDF_FOLDER = "data"
DB_PATH = "vector_db"

# ---------------------------------------------------
# LOAD MODEL
# ---------------------------------------------------
@st.cache_resource
def load_model():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        temperature=0
    )

llm = load_model()

# ---------------------------------------------------
# LOAD VECTOR DB
# ---------------------------------------------------
@st.cache_resource
def load_db():

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-base-en-v1.5"
    )

    # Load existing DB
    if os.path.exists(DB_PATH):
        return FAISS.load_local(
            DB_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

    # Load PDFs
    files = [
        os.path.join(PDF_FOLDER, f)
        for f in os.listdir(PDF_FOLDER)
        if f.endswith(".pdf")
    ]

    if not files:
        st.error("No PDF files found in data folder.")
        st.stop()

    docs = []

    for file in files:
        loader = PyMuPDFLoader(file)
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=250
    )

    chunks = splitter.split_documents(docs)

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local(DB_PATH)

    return db


db = load_db()

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "checked" not in st.session_state:
    st.session_state.checked = False

if "diabetes_type2" not in st.session_state:
    st.session_state.diabetes_type2 = None

# ---------------------------------------------------
# ANSWER FUNCTION
# ---------------------------------------------------
def answer_from_pdfs(question):

    retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 4,
            "fetch_k": 20
        }
    )

    docs = retriever.get_relevant_documents(question)

    # Fallback if no docs found
    if not docs:

        fallback_prompt = f"""
        You are a Type 2 Diabetes assistant.

        Answer the question in a simple and safe way.

        Rules:
        - Only answer if question is related to Type 2 diabetes.
        - Do NOT give medical prescriptions.
        - Keep answer simple and educational.
        - If unsure, say you are not certain.

        Question:
        {question}

        Answer:
        """

        return llm.invoke(fallback_prompt).content

    # Create context
    context = "\n\n".join([
        doc.page_content[:1200]
        for doc in docs
    ])

    # Personalization
    user_type = st.session_state.diabetes_type2

    if user_type == "Yes":
        personal_context = (
            "The user has Type 2 diabetes. "
            "Give practical and helpful advice."
        )
    else:
        personal_context = (
            "The user is asking for general awareness."
        )

    # Main prompt
    prompt = f"""
{personal_context}

You are a friendly Type 2 Diabetes Assistant.

Your goal is to help Type 2 diabetes patients understand and manage their condition.

Rules:
1. Answer primarily using the PDF context.
2. If basic explanation is needed, you can use general knowledge.
3. Explain in simple, clear language.
4. If possible, give practical advice.
5. If question is not related to Type 2 diabetes, say:
   "This assistant only supports Type 2 diabetes related questions."
6. If answer is not found, say:
   "I could not find enough evidence in uploaded PDF files."
7. Use bullet points if helpful.
8. Keep answers short and practical.

Tone:
- Friendly
- Supportive
- Easy to understand

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt).content

    # Weak-answer fallback
    if "not find enough evidence" in response.lower():

        fallback_prompt = f"""
        You are a Type 2 Diabetes assistant.

        Answer the question in a simple and safe way.

        Rules:
        - Only answer if question is related to Type 2 diabetes.
        - Do NOT give medical prescriptions.
        - Keep answer simple and educational.

        Question:
        {question}

        Answer:
        """

        return llm.invoke(fallback_prompt).content

    return response.strip()

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.title("🩺 Diabetes Nutrition Assistant")

# ---------------------------------------------------
# GREETING
# ---------------------------------------------------
st.info("Hi 👋 I hope you are doing great today!")

# ---------------------------------------------------
# USER TYPE SELECTION
# ---------------------------------------------------
if not st.session_state.checked:

    st.subheader("Are you a Type-2 Diabetes Patient?")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("✅ Yes"):

            st.session_state.diabetes_type2 = "Yes"

            st.session_state.checked = True

            st.rerun()

    with col2:

        if st.button("❌ No"):

            st.session_state.diabetes_type2 = "No"

            st.session_state.checked = True

            st.rerun()

# ---------------------------------------------------
# MAIN APPLICATION
# ---------------------------------------------------
if st.session_state.checked:

    if st.session_state.diabetes_type2 == "Yes":
        st.success("You selected: Type-2 Diabetes Patient")
    else:
        st.success("You selected: General User")

    st.caption(
        "Ask diabetes-related questions based on uploaded PDFs."
    )

    # ---------------------------------------------------
    # IMAGE UPLOAD UI
    # ---------------------------------------------------
    st.subheader("🍔 Upload Food Image")

    uploaded_file = st.file_uploader(
        "Upload food image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Food Image",
            use_container_width=True
        )

        st.success("Food image uploaded successfully!")

    # ---------------------------------------------------
    # SHOW CHAT HISTORY
    # ---------------------------------------------------
    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):

            st.markdown(msg["content"])

    # ---------------------------------------------------
    # CHAT INPUT
    # ---------------------------------------------------
    user_input = st.chat_input(
        "Ask your question..."
    )

    if user_input:

        # Store user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        # Show user message
        with st.chat_message("user"):

            st.markdown(user_input)

        # Generate assistant answer
        with st.chat_message("assistant"):

            with st.spinner("Searching PDFs..."):

                answer = answer_from_pdfs(
                    user_input
                )

                st.markdown(answer)

        # Store assistant message
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )