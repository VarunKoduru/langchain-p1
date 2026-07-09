# pyrefly: ignore [missing-import]
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation")

model = ChatHuggingFace(llm=llm)
res = model.invoke("Messi is from which country")
print(res.content)