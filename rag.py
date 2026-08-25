import numpy as np

from google import genai
from dotenv import load_dotenv

from data import company_documents


load_dotenv()

client = genai.Client()


# Create embeddings for company documents
document_embeddings = []

for document in company_documents:

    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=document
    )

    document_embeddings.append(
        result.embeddings[0].values
    )


def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


def retrieve_company_context(question: str):

    # Create embedding for the question
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=question
    )

    question_embedding = result.embeddings[0].values

    # Compare question with all company documents
    scores = []

    for embedding in document_embeddings:

        score = cosine_similarity(
            question_embedding,
            embedding
        )

        scores.append(score)

    # Find most relevant document
    best_index = np.argmax(scores)

    return company_documents[best_index]
