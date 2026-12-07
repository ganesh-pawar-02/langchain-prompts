from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

messages = [SystemMessage(content="you are a helpful assitant"),
            HumanMessage(content="tell me about langchain")]

result = model.invoke(messages)


messages.append(AIMessage(content=result.content))

print(messages)

