import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 50)
print("CUSTOMER DEMOGRAPHIC ANALYSIS PROJECT")
print("=" * 50)

# Check if dataset exists
if not os.path.exists("customer_demographics.csv"):
    print("ERROR: customer_demographics.csv file not found.")
    exit()

try:
    # Load dataset
    df = pd.read_csv("customer_demographics.csv")

    print("\nDataset Loaded Successfully!\n")

    print("First 5 Records:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nAverage Age:")
    print(round(df["Age"].mean(), 2))

    print("\nAverage Income:")
    print(round(df["Income"].mean(), 2))

    print("\nAverage Purchase Amount:")
    print(round(df["Purchase_Amount"].mean(), 2))

    print("\nGender Distribution:")
    print(df["Gender"].value_counts())

    print("\nOccupation Distribution:")
    print(df["Occupation"].value_counts())

    # Age Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Age"], bins=5)
    plt.title("Age Distribution")
    plt.show()

    # Gender Distribution
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="Gender")
    plt.title("Gender Distribution")
    plt.show()

    # Occupation Distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="Occupation")
    plt.title("Occupation Distribution")
    plt.xticks(rotation=45)
    plt.show()

    # Income Distribution
    plt.figure(figsize=(6, 4))
    sns.boxplot(y=df["Income"])
    plt.title("Income Distribution")
    plt.show()

    print("\nAnalysis Completed Successfully!")

except pd.errors.EmptyDataError:
    print("ERROR: CSV file is empty.")

except pd.errors.ParserError:
    print("ERROR: CSV file format is invalid.")

except Exception as e:
    print("Unexpected Error:")
    print(e)
    