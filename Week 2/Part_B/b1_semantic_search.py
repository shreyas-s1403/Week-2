from sentence_transformers import SentenceTransformer
import numpy as np

SENTENCES = [
    "Refunds are processed within 5 working days.",
    "We use AES-256 encryption to protect customer data.",
    "Our office is open Monday to Friday, 9 AM to 6 PM.",
    "You can return any product within 30 days of delivery.",
    "Passwords are stored as salted hashes, never in plain text.",
    "Delivery to metro cities takes 2 to 3 days.",
    "Cancelled orders are refunded to the original payment method.",
    "Two-factor authentication can be enabled in account settings.",
]

def cosine_similarity(a, b):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.shape != b.shape:
        raise ValueError("Vectors must have the same dimensions.")
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors.")
    return float(np.dot(a, b) / (na * nb))

def search(query, model, sentence_vectors, k=3):
    if k <= 0:
        raise ValueError("k must be greater than 0.")
    query_vector = model.encode(query, convert_to_numpy=True)
    results = [
        (sentence, cosine_similarity(query_vector, vector))
        for sentence, vector in zip(SENTENCES, sentence_vectors)
    ]
    results.sort(key=lambda item: item[1], reverse=True)
    return results[:min(k, len(results))]

def main():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    sentence_vectors = model.encode(SENTENCES, convert_to_numpy=True)
    for query in ["How do I get my money back?", "Is my data safe?"]:
        print(f"\nQuery: {query}")
        for rank, (sentence, score) in enumerate(search(query, model, sentence_vectors), 1):
            print(f"{rank}. {sentence} (score: {score:.4f})")

if __name__ == "__main__":
    main()
