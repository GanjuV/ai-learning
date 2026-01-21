from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

embedding = HuggingFaceEndpointEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

result = embedding.embed_query("What is the capital of India ?")  # Invoke the model with a prompt

print(str(result))  # Print the result