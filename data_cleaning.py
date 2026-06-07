import pandas as pd

df = pd.read_csv("C:/Users/acer/OneDrive/Documents/EDA Project/data/Titanic-Dataset.csv")

print("Missing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df.fillna(df.mean(numeric_only=True), inplace=True)

df.to_csv("C:/Users/acer/OneDrive/Documents/EDA Project/data/Titanic-Dataset.csv", index=False)

print("Data Cleaned Successfully")
