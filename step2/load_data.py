import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text

df = pd.read_csv("../step1/data.csv", index_col=0) #index_col tells pandas taht unnamed first column is just a row number, makes sure it doesnt become a real column (IMPORTANT)

# CONNECTION TO DB
# my database addy (TAP IN) userm password, host, port, database name.
engine = create_engine(
    "postgresql+psycopg2://analyst:changeme@localhost:5433/pokemon"
)


# this creates a table called pokemon and fills it. if_exists allows for script rertun safely
df.to_sql("pokemon", engine, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows")
