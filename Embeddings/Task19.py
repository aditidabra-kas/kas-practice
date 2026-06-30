from openai import OpenAI
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="password"
)

def search(query):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    )

    query_embedding = response.data[0].embedding

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            name,
            embedding <=> %s::vector AS distance
        FROM products
        ORDER BY embedding <=> %s::vector
        LIMIT 5;
        """,
        (query_embedding, query_embedding)
    )

    return cur.fetchall()

results = search("wireless headphones")

for row in results:
    print(row)