from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model="claude-3.0")
res = model.invoke("What is the capital of Telangana")
print(res.content)