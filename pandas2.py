import pandas as pd

data = pd.read_csv("test.csv")

#particular column out of condition
'''child_names = data.loc[data["Age"] < 18, "Name"]
print(child_names)

#slicing
print(data.iloc[17:30, 5:15])


#changing value in dataset
data.iloc[1:5, 5] = "John Bendo"
print(data["Name"])

##save data to local
data.to_csv("changedData.csv")

#creating a new column in data frame

data["Test"] = data["Fare"] + 2
data["Test2"] = data["Fare"]// data["Age"]

#renaming columns
data_renamed = data.rename(
    columns= {
        "Pclass":"Passenger Class"
        "SibSp":"Siblings"
    }
)

print(data_renamed.info())

#performing mathematical operation on multiple columns together
print(data["Age"].mean())

print(data.agg({
    "Age":["min","max","median"],
    "Fare":["min","max","median"]
}))

print(data.groupby("Sex")["Age"].mean())

print(data.groupby("Pclass")["Fare"].mean())

print(data.groupby("Pclass")["Age"].mean())

print(data.groupby(["Sex","Pclass"])["Fare"].mean())


print(data.groupby("Sex")["Sex"].count())

print(data["Sex"].value_counts())'''

data.sort_values(by="Age",ascending=False)
print(data[["Name","Age"]].head(10))
print(data.head(10))