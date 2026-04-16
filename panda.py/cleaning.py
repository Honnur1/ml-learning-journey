import pandas as pd
import numpy as np

data = {
    "Name": ["Amit", "Ravi", None, "John", "Anu"],
    "Age": [22, None, 23, 28, 21],
    "Salary": [30000, 50000, None, 60000, 35000]
}

df = pd.DataFrame(data)
print(df)


# Check Missing Values
print(df.isnull())

#Count missing values
print(df.isnull().sum())

#Remove Missing Values
df.dropna(inplace=True)
print(df)

#Fill Missing Values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Name"].fillna("Unknown", inplace=True)

#Remove Duplicates
df.drop_duplicates(inplace=True)

#Fix Data Types
print(df.dtypes)
df["Age"] = df["Age"].astype(int)

#Rename Columns
df.rename(columns={"Salary": "Income"}, inplace=True)