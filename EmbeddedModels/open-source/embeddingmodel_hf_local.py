from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documnet = [
    "LangChain is a framework for developing applications powered by language models.",
    "It enables developers to build applications that can understand and generate human-like text.",
    "LangChain provides tools for prompt management, memory, and integration with various data sources."
]
# vector = embedding.embed_query("What is the capital of India ?")  # Invoke the model with a prompt
vector = embedding.embed_documents(documnet)  # Invoke the model with a prompt
print(str(vector))  # Print the result

