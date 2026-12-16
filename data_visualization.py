
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Sample dataset
data = {
    'Age': [18, 20, 21, 22, 23, 24, 25, 26, 27, 28],
    'Marks': [45, 55, 60, 65, 70, 75, 80, 85, 90, 95],
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Attendance': [50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
}

df = pd.DataFrame(data)

# 1. Box Plot
plt.figure(figsize=(6, 4))
sns.boxplot(y=df['Marks'])
plt.title("Box Plot of Marks")
plt.ylabel("Marks")
plt.show()

# 2. Histogram
plt.figure(figsize=(6, 4))
plt.hist(df['Marks'], bins=5, edgecolor='black')
plt.title("Histogram of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 3. Heatmap
plt.figure(figsize=(6, 4))
correlation = df.corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

# 4. Scatter Plot
plt.figure(figsize=(6, 4))
plt.scatter(df['Study_Hours'], df['Marks'])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
