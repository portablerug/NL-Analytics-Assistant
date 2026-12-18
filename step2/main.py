import os
import anthropic
from fastapi import FastAPI
from sqlalchemy import create_engine, text

app = FastAPI()

engine = create_engine(
    os.environ["DATABASE_URL"]
)

@app.get("/")
def home():
    return{"message":"API is running"}

@app.get("/count")
def count():
    with engine.connect() as conn:
        n = conn.execute(text("SELECT count(*) FROM pokemon")).scalar()
    return {"pokemon_rows": n}

# test end point for anthropic api
client = anthropic.Anthropic()

@app.get("/ping-claude")
def ping_claude():
    msg = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=100,
        messages=[{"role": "user", "content": "What is the capital of Mexico?"}]
    )
    return {"reply": msg.content[0].text}


