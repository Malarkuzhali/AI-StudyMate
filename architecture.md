
# AI StudyMate - System Architecture

```mermaid
flowchart TD
    A[Student] --> B[Streamlit Web Application]

    B --> C[Upload PDF]
    C --> D[PyMuPDF: Extract Text]
    D --> E[Text Chunking]
    E --> F[Sentence Transformers: Embeddings]
    F --> G[ChromaDB: Store Document Chunks]

    B --> H[Student Question]
    H --> I[Question Embedding]
    I --> J[ChromaDB: Retrieve Relevant Chunks]
    G --> J

    J --> K[Gemini API: Generate Grounded Answer]
    K --> L[Display Answer with Source and Page Number]
    L --> A

    B --> M[Quiz and Flashcard Module]
    M --> N[Gemini API: Generate Quiz]
    N --> O[SQLite: Store Scores and Progress]
```
