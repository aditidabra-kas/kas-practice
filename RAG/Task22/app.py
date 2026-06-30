from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI

from langchain_community.vectorstores import PGVector

from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

loader = TextLoader("products.txt")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=20
)

chunks = splitter.split_documents(docs)

embeddings = OpenAIEmbeddings()

vectorstore = PGVector.from_documents(
    documents=chunks,
    embedding=embeddings,
    connection_string="postgresql://user:password@localhost:5432/vector_db"
)

retriever = vectorstore.as_retriever(search_kwargs={"k":3})

question = "Which laptop has 16GB RAM?"

docs = retriever.invoke(question)

context = "\n".join(doc.page_content for doc in docs)

prompt = ChatPromptTemplate.from_template("""
Use the context below to answer.

Context:
{context}

Question:
{question}
""")

llm = ChatOpenAI(model="gpt-4o-mini")

chain = prompt | llm

response = chain.invoke({
    "context": context,
    "question": question
})

print(response.content)