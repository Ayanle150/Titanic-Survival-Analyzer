# Titanic Survival Analyzer
# Made by: Ayanle Mohamed
# Date: October 2024
# Just messing around with data to see who survived the Titanic
 
import pandas as pd
import duckdb
import seaborn as sns
import matplotlib.pyplot as plt
 
# Load the Titanic data (it's in Parquet format, right now its cool in data engienring world)
data_path = "Data/titanic.parquet"
df = pd.read_parquet(data_path)
 
# Checking what data we have. Info and missing values
print("Info about the dataset:")
print(df.info())
print("\nMissing stuff:")
print(df.isnull().sum())
 
# Cleaning part of the code.
 
# Age is missing for some people, so filling it with the middle value
df["Age"].fillna(df["Age"].median(), inplace=True)
 
# Some people didn't have an 'Embarked' value, so we'll just use the most common one
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)
 
# Cabin is super empty, so removing it
if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)
 
# These columns are like categories, so im gonna use them this way.
df["Sex"] = df["Sex"].astype("category")
df["Embarked"] = df["Embarked"].astype("category")
df["Pclass"] = df["Pclass"].astype("category")
 
# making new columns for me to see better data.
df["family_size"] = df["SibSp"] + df["Parch"] 
df["is_alone"] = (df["family_size"] == 0).astype(int)  
 
# Seeing if all is still correct.
print("\nAfter cleaning:")
print(df.describe(include="all"))
 
# Duckdb part of the code.
con = duckdb.connect()
con.register("titanic", df)
 
# Duckdb SQL query to see survival rate by class. 
query = """
SELECT 
    Pclass AS pclass,
    Sex AS sex,
    COUNT(*) AS total_passengers,
    SUM(CASE WHEN Survived = 1 THEN 1 ELSE 0 END) AS survivors,
    ROUND(SUM(CASE WHEN Survived = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS survival_rate
FROM titanic
GROUP BY Pclass, Sex
ORDER BY survival_rate DESC;
"""
 
result = con.execute(query).fetchdf()
print("\nSurvival rate by class and gender:")
print(result)
 
# this is the visualization part of the code.
sns.set(style="whitegrid")
plt.figure(figsize=(8, 6))
sns.barplot(data=result, x="pclass", y="survival_rate", hue="sex")
plt.title("Who Survived More: Class vs Gender")
plt.ylabel("Survival Rate (%)")
plt.xlabel("Passenger Class")
plt.tight_layout()
plt.show()