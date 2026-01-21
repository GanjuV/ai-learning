from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
chat_model = ChatAnthropic(model='claude-2')  # Initialize the Anthropic

result = chat_model.invoke("Explain the theory of relativity in simple terms.")  # Invoke the model with a prompt
print(result)  # Print the result