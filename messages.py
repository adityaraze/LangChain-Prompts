from langchain_core.messages import HumanMessage,AIMessage,SystemMessage
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(model='models/gemini-flash-latest')

messages = [
    HumanMessage(content='You are aa helpful assistent'),
    HumanMessage(content='Tell me abount langchain')
]

result = llm.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)
