from langchain_openai  import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()

OpenAI_llm = OpenAI(model="gpt-3.5-turbo", temperature=0.9)

response = OpenAI_llm.invoke("What is the capital of France?")

print(response)