# ElectroAI

ElectroAI is an AI-powered electronics shopping assistant that leverages Retrieval-Augmented Generation (RAG) to provide accurate, context-aware product recommendations and comparisons. The application combines semantic search with a Large Language Model (LLM) to help users discover products using natural language queries.

The project is built with Python, Streamlit, ChromaDB, Sentence Transformers, and Groq's Llama 3.3 model.

---

## Features

- Natural language product search
- Semantic retrieval using vector embeddings
- Context-aware product recommendations
- Product comparison
- Conversational follow-up support
- Interactive web interface
- Fast inference using Groq LLM

---

## Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python 3.12 |
| Frontend | Streamlit |
| Vector Database | ChromaDB |
| Embedding Model | all-MiniLM-L6-v2 |
| Large Language Model | Groq Llama 3.3 70B Versatile |
| Data Processing | Pandas |
| Environment Management | python-dotenv |

---

## System Architecture

```
User Query
    │
    ▼
Streamlit Interface
    │
    ▼
Embedding Generation
(Sentence Transformers)
    │
    ▼
ChromaDB Vector Search
    │
    ▼
Relevant Product Context
    │
    ▼
Groq LLM
    │
    ▼
Generated Response
```

---

## Project Structure

```
ElectroAI/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── electronics_product.csv
│   └── cleaned_products.csv
│
├── scripts/
│   ├── clean_data.py
│   ├── create_vector_db.py
│   └── ingest_products.py
│
├── services/
│   ├── embeddings.py
│   ├── retriever.py
│   └── llm_service.py
│
└── test_retriever.py
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/zaidpathan706/ElectroAI.git
cd ElectroAI
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the environment.

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

```env
GROQ_API_KEY=YOUR_API_KEY
```

---

## Running the Application

Create the vector database.

```bash
python scripts/create_vector_db.py
```

Launch the application.

```bash
streamlit run app.py
```

---

## Example Queries

- Recommend a gaming laptop under ₹60,000.
- Compare ASUS TUF Gaming A15 and Lenovo IdeaPad Gaming 3.
- Suggest a smartphone with the best camera under ₹20,000.
- Which product offers better performance?
- Show laptops with 16 GB RAM.

---

## Future Enhancements

- Conversation memory
- Product image support
- Purchase links
- Price tracking
- Multi-category product search
- User authentication
- Voice-based interaction

---

## Author

**Mohammed Zaid Pathan**

GitHub: https://github.com/zaidpathan706

LinkedIn: https://www.linkedin.com/in/zaid-pathan-637267304/

---

## License

This project is licensed under the MIT License.
