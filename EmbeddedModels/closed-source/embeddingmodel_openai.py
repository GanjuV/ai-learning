from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
embedding_model = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)  # Initialize the OpenAI Embedding Model.  
# dimensions the vector size.
result = embedding_model.embed_query("Delhi is the capital of India.")  # Example of embedding a query

print(str(result))  # Print the result