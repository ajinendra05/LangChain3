# from langchain.chat_models import ChatHuggingFace

from langchain_huggingface  import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv


load_dotenv()

# HuggingFaceHub_llm = HuggingFaceHubChat(model="NousResearch/NousResearch-2-Pro-Mistral-7B-GGUF", temperature=0.9)

hf_llm = HuggingFaceEndpoint(
   repo_id="deepseek-ai/DeepSeek-R1-0528",
    task="text-generation",
    max_new_tokens=512,
    do_sample=False,
    repetition_penalty=1.03,
    provider="auto",  # let Hugging Face choose the best provider for you
)

model = ChatHuggingFace(llm=hf_llm)

result = model.invoke("What is the capital of France?")

print(result.content)