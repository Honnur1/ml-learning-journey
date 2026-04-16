import pandas as pd

s=pd.Series([1,2,3,4,5])
print(s)
print(s[1])



data={
    "Name":["Christ", "Honey"],
    "Age":[22,25]
}
df=pd.DataFrame(data)
print(df)
print(df["Name"])
print(df["Age"])
print(df["Name"][1])

# prints rows where age is greater than 23
print(df[df["Age"] > 23])



data = {
    "Name": ["A", "B", "C", "D"],
    "Age": [22, 25, 30, 28],
    "Marks": [80, 60, 90, 70]
}

df = pd.DataFrame(data)
print(df)
#Both must be TRUE
print(df[(df["Age"] > 25) & (df["Marks"] > 75)])

# At least one condition must be TRUE
print(df[(df["Age"] >25) | (df["Marks"] >75)])



import os

df = pd.read_csv(r"D:\honnur\TensorFlow\datasets\students.csv")

print(df)
print(os.path.exists(r"D:\honnur\TensorFlow\datasets\students.csv"))
print(os.getcwd())

