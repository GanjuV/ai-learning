from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

llm = HuggingFacePipeline.from_model_id(
      model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", 
      task="text-generation", 
      pipeline_kwargs=dict({"max_new_tokens": 100, "temperature": 0.7} )
    )
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.  

result = model.invoke("What is the capital of India ?")  # Invoke the model with a prompt
print(result.content)  # Print the result