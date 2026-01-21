from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
embedding_model = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)  # Initialize the OpenAI Embedding Model.  
# dimensions the vector size.
document=[
    "LangChain is a framework for developing applications powered by language models.",
    "It enables developers to build applications that can understand and generate human-like text.",
    "LangChain provides tools for prompt management, memory, and integration with various data sources."
]
result = embedding_model.embed_documents(document)  # Example of embedding a document

print(str(result))  # Print the result