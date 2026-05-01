# System Architecture Diagram

```mermaid
flowchart TD
    A[User uploads course/project document] --> B[Document Loader]
    B --> C[Text Chunker]
    C --> D[TF-IDF Retriever]
    E[User asks natural-language question] --> D
    D --> F[Top Evidence Chunks + Similarity Scores]
    F --> G[Guardrail Layer]
    G -->|Enough evidence| H[Grounded Answer + Sources]
    G -->|Weak evidence or adversarial prompt| I[Refusal / No Evidence Response]
    H --> J[Streamlit UI or CLI Output]
    I --> J
    K[Evaluation Script] --> D
    K --> G
    K --> L[Pass/Fail Reliability Summary]
```
