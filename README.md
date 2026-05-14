🩺 Diabetes Nutrition Assistant
AI-powered Diabetes Nutrition Assistant built using Streamlit, LangChain, FAISS, and Gemini AI.

📌 Project Overview
The Diabetes Nutrition Assistant is an AI-powered healthcare chatbot designed to help users better understand diabetes-related nutrition and lifestyle information through conversational interaction.
The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded medical PDF documents and generate contextual responses using Gemini AI.
The application also supports:
	•	Personalized responses based on user type
	•	Medical PDF question answering
	•	Food image upload functionality
	•	Conversational chatbot interaction
	•	Streamlit-based interactive interface

🚀 Features
✅ Personalized User Experience
Users can select:
	•	Type-2 Diabetes Patient
	•	General User
The chatbot dynamically changes its response style and recommendations based on the selected user type.

✅ AI-Powered PDF Question Answering
The system retrieves relevant information from uploaded diabetes-related medical PDFs before generating responses.
This helps improve:
	•	Response relevance
	•	Context awareness
	•	Information accuracy

✅ Food Image Upload Support
Users can upload food images directly into the application.
Future enhancements include:
	•	Food recognition
	•	Diabetes-friendly dietary analysis
	•	Gemini Vision integration

✅ Conversational AI Interface
The chatbot provides user-friendly conversational responses through a Streamlit web application.

🧠 Technologies Used
Technology
Purpose
Python
Core programming language
Streamlit
Web application framework
LangChain
RAG workflow orchestration
FAISS
Vector database for semantic retrieval
Gemini AI
Conversational response generation
HuggingFace Embeddings
Text embeddings generation
PyPDFLoader
PDF document processing

🔄 System Workflow
	1	User uploads medical PDF documents
	2	PDFs are split into chunks
	3	Embeddings are generated from text chunks
	4	FAISS stores vector embeddings
	5	User asks a question
	6	FAISS retrieves relevant document chunks
	7	Gemini AI generates contextual response
	8	Streamlit displays final conversational output

⚙️ Challenges & Solutions
Challenge
Solution
Handling large PDF documents
FAISS-based retrieval
Improving response relevance
Chunk size & overlap tuning
Managing document chunking
Recursive text splitter
Gemini API compatibility
Fallback prompting strategy
Multimodal integration
Modular Streamlit upload component

📊 Key Learning Outcomes
Through this project, I gained hands-on experience with:
	•	Retrieval-Augmented Generation (RAG)
	•	Vector databases
	•	Conversational AI systems
	•	Prompt engineering
	•	Streamlit deployment
	•	Semantic search workflows
	•	AI application development

▶️ Run Locally
1️⃣ Clone Repository
git clone https://github.com/Nithish-36/diabetes-nutrition-assistant.git

2️⃣ Navigate To Project Folder
cd diabetes-nutrition-assistant

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Add Google API Key
Create:
.streamlit/secrets.toml
Add:
GOOGLE_API_KEY="your_api_key"

5️⃣ Run Streamlit Application
streamlit run app.py

📷 Future Improvements
	•	Food image analysis using Gemini Vision
	•	Voice-based interaction
	•	Multi-language support
	•	Blood sugar tracking
	•	Mobile application deployment
	•	Personalized meal recommendations

👨‍💻 Author
Nithish Kumar Reddy Yerreddy
Master’s in Data Science University at Buffalo

⭐ GitHub Repository
If you found this project interesting, feel free to star the repository.
