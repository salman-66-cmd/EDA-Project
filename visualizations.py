import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:/Users/acer/OneDrive/Documents/EDA Project/data/Titanic-Dataset.csv")

# Histogram
df.hist(figsize=(10,8))
plt.savefig("C:/Users/acer/OneDrive/Documents/EDA Project/reports/histogram.png")

# Correlation Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")
plt.savefig("C:/Users/acer/OneDrive/Documents/EDA Project/reports/correlation_heatmap.png")

# Boxplot
plt.figure(figsize=(10,6))
sns.boxplot(data=df)
plt.xticks(rotation=90)
plt.savefig("C:/Users/acer/OneDrive/Documents/EDA Project/reports/boxplot.png")

print("Charts Generated")
