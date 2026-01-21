from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documnet = [
  "Sachin Tendulkar – Master Blaster of world cricket",
  "Virat Kohli – Modern-day run machine",
  "MS Dhoni – Calm finisher and legendary captain",
  "Brian Lara – Elegant left-handed record breaker",
  "Jacques Kallis – Greatest all-rounder of his era"
]

query = "tell me about murli dharan"

doc_embeddings = embedding.embed_documents(documnet)  # Embed the documents
query_embedding = embedding.embed_query(query)  # Embed the query

# Compute cosine similarities between the query and document embeddings
similarities = cosine_similarity([query_embedding], doc_embeddings)[0]

# Get the index of the most similar document using numpy
# most_similar_doc_index = np.argmax(similarities)
# print(f"Most similar document to the query '{query}':")
# print(documnet[most_similar_doc_index])
# print(f"Similarity Score: {similarities[most_similar_doc_index]}")

# print("All similarity scores:")
# for i, score in enumerate(similarities):
#     print(f"Document: {documnet[i]} - Similarity Score: {score}") 

# Without numpy
index, score = max(enumerate(similarities), key=lambda x: x[1])
print(f"Most similar document to the query '{query}':")
print(documnet[index])
print(f"Similarity Score: {score}")