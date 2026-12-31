import pandas as pd

students = {
    "ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Name": ["Ram", "Shyam", "Sita", "Gita", "Hari", "Rita", "Krishna", "Nita", "Ramila", "Suman"],
    "Age": [20, 21, 20, 22, 21, 23, 20, 22, 21, 23],
    "Gender": ["Male", "Male", "Female", "Female", "Male", "Female", "Male", "Female", "Female", "Male"],
    "Department": ["IT", "Computer", "IT", "Computer", "Civil", "IT", "Civil", "Computer", "IT", "Civil"],
    "Marks": [85, 72, 92, 65, 78, 88, 55, 95, 68, 82],
    "Attendance": [90, 85, 95, 80, 88, 92, 70, 98, 75, 89]
}

df = pd.DataFrame(students)
print(type(df))
print(df.info())
print(df.head())
print(df.tail())
print(df.sample(3))
print(df.shape)
print(df.describe())
print()
print()


