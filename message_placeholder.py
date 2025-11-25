from langchain.prompts import ChatPromptTemplate,MessagesPlaceholder



#chat template

chat_template = ChatPromptTemplate.from_messages([
    ('system','You are a help full customer support AI Agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}'),
])

#load chat history

chat_history = []

with open('chat_history.txt') as f:
    chat_history.append(f.readline())

# create prompt

prompt = chat_template.invoke({'chat_history':chat_history,'query':'Where is my refund?'})

print(prompt)

