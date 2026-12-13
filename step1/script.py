import pandas as pd

# reading csv
data = pd.read_csv("data.csv")
print(data.head(10))

# run this through the container using
# -  docker build
# - and then docker run