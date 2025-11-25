from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage

load_dotenv()

llm = ChatGoogleGenerativeAI(model='models/gemini-flash-latest')

# result = llm.invoke("What is the capital of India?")

# print(result.content)

chat_history = [
    HumanMessage(content="You are a helpful AI Assistent")
]

while True:
    user_input = input('You : ')
    chat_history.append(HumanMessage(content=user_input))
    # chat_history.append(user_input)

    if user_input == 'exit':
        break
    else:
        result = llm.invoke(chat_history)
        # chat_history.append(result.content)
        chat_history.append(AIMessage(content=result.content))
        print("AI : ",result.content)
