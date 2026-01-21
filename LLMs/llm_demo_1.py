from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = OpenAI(model='gpt-3.5-turbo-instruct') # Initialize the OpenAI LLM
result = llm.invoke("Tell me a joke about programming.")  # Invoke the LLM with a prompt

print(result)  # Print the result