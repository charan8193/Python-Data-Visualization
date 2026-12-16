import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Sample dataset
data = {
    "Name": ["A", "B", "C", "D", "E", "F"],
    "Age": [18, 20, 22, 25, 30, 35],
    "Marks": [45, 60, 70, 80, 90, 95]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# ---------------- NORMALIZATION ----------------

# Min-Max Normalization
scaler = MinMaxScaler()
df["Normalized_Marks"] = scaler.fit_transform(df[["Marks"]])

print("\nAfter Normalization:")
print(df[["Marks", "Normalized_Marks"]])

# ---------------- BINNING ----------------

# Divide marks into categories
df["Binning"] = pd.cut(
    df["Marks"],
    bins=[0, 50, 75, 100],
    labels=["Low", "Medium", "High"]
)

print("\nAfter Binning:")
print(df[["Marks", "Binning"]])

# ---------------- VISUALIZATION ----------------

plt.figure(figsize=(12, 5))

# Original vs Normalized values
plt.subplot(1, 2, 1)
plt.plot(df["Name"], df["Marks"], marker="o", label="Original Marks")
plt.plot(df["Name"], df["Normalized_Marks"], marker="s",
         label="Normalized Marks")
plt.title("Normalization")
plt.xlabel("Students")
plt.ylabel("Values")
plt.legend()
plt.grid()

# Binning visualization
plt.subplot(1, 2, 2)
plt.bar(df["Name"], df["Marks"])
plt.title("Binning of Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(axis="y")

plt.tight_layout()
plt.show()
