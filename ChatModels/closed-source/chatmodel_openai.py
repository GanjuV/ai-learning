from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
chat_model = ChatOpenAI(model='gpt-4')  # Initialize the OpenAI Chat Model.  
# temperature controll the creativity of responses.
# max_completion_tokens limits the length of the response.

result = chat_model.invoke("Explain the theory of relativity in simple terms.")  # Invoke the model with a prompt
print(result)  # Print the result