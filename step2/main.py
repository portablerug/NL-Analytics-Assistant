from fastapi import FastAPI
from sqlalchemy import create_engine, text

app = FastAPI()

engine = create_engine(
    "postgresql+psycopg2://analyst:changeme@db:5432/pokemon"
)

@app.get("/")
def home():
    return{"message":"API is running"}

@app.get("/count")
def count():
    with engine.connect() as conn:
        n = conn.execute(text("SELECT count(*) FROM pokemon")).scalar()
    return {"pokemon_rows": n}






