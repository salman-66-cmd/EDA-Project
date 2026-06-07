import pandas as pd

df = pd.read_csv("C:/Users/acer/OneDrive/Documents/EDA Project/data/Titanic-Dataset.csv")

print("Dataset Shape:", df.shape)

print("\nStatistical Summary")
print(df.describe())

print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))
