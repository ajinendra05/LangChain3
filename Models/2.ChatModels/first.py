from langchain_openai  import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

OpenAI_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)