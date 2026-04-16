
# mini project : Employee Data Analysis
import pandas as pd

data = {
    "Name": ["Christ", "Honey", "Mouny", "John", "Poorna"],
    "Age": [22, 25, 23, 28, 21],
    "Salary": [30000, 50000, 45000, 60000, 35000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}

df = pd.DataFrame(data)
print(df)
# Basic Analysis
print("\nAverage Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

#Filtering
high_salary = df[df["Salary"] > 40000]
print("\nHigh Salary Employees:\n", high_salary)

#Employees in IT department
it_emp = df[df["Department"] == "IT"]
print("\nIT Employees:\n", it_emp)

#Multiple Condition
result = df[(df["Salary"] > 40000) & (df["Age"] < 26)]
print("\nYoung High Earners:\n", result)

# Add New Column
df["Category"] = df["Salary"].apply(
    lambda x: "High" if x > 45000 else "Medium" if x > 35000 else "Low"
)

print("\nUpdated Data:\n", df)

#Sorting
sorted_df = df.sort_values(by="Salary", ascending=False)
print("\nSorted by Salary:\n", sorted_df)