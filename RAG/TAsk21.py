from openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_template(
"Answer this question: {question}"
)

chain = prompt | llm

response = chain.invoke({
    "question":"What is Artificial Intelligence?"
})

print(response.content)