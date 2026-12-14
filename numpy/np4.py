import numpy as np
import pandas as pd

marks=np.array([[78,82,72,86],
               [38,70,72,75],
               [88,92,85,74],
               [35,55,42,63]])
print(marks)

data={
    "name":["neha","rohit","swara","reva"],
    "python":[78,82,72,86],
    "dsa":[38,70,72,75],
    "adbms":[88,92,85,74],
    "nt":[35,55,42,63]
}
df=pd.DataFrame(data)
print(df)

# understanding series
marks=pd.Series([78,82,72,86],
index=["neha","rohit","swara","reva"])
print(marks)

# accessing series elemets
print(marks["neha"])
print(marks["swara"])

# series operations
print("Marks mean:",marks.mean())
print("max marks",marks.max())
print("min marks:",marks.min())
print("sum of marks:",marks.sum())

# understand dataframe properties
print("shape :",df.shape)  #tells number of rows,columns
print("column heads:",df.columns) #displays the column heads
print(df.index)  #displays start,end,and step
print(df.size) #diplays total number of elements
print(df.dtypes) #display datatype

# selecting rows and columns
# selecting one column
print(df["name"])

# selecting multiple columns at a time
print(df[["name","python","dsa"]])

# selecting one row
print(df.loc[0]) #data of index 0 is fetched
print(df.loc[3]) #data of index 3 is fetched

# selecting multiple rows
print(df.loc[1:3]) # data from index 1 to 3 is displayed

#slicing ; data at 0 index of python is fetched
print(df.loc[0,"python"])

# add a new column 
df["total"]=df["python"]+df["dsa"]+df["adbms"]+df["nt"]
print(df)
print(df.shape)

# calculate average
df["average"]=df[["python","dsa","adbms","nt"]].mean(axis=1)
print(df)

# renaming a column
df.rename(columns={"nt":"net tech"},inplace=True)
print(df)

# deleting a column
df.drop(columns=["average"],inplace=True)
print(df)