from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file  
chat_model = ChatGoogleGenerativeAI(model='gemini-1.5-pro')  # Initialize the Google Gemini Chat Model.
result = chat_model.invoke("Explain the theory of relativity in simple terms.")  # Invoke the model with a prompt
print(result)  # Print the result