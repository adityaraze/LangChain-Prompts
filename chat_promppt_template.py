from langchain.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate.from_messages([
    ('system','You are a helpful {domain} expert'),
    ('human',"Explain me about {topic} in details")
])

prompt = chat_template.invoke({'domain':'cricket','topic':'dusra'})
print(prompt)