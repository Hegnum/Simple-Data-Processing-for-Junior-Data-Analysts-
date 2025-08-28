#Importing Pandas
import pandas as pd 

#Reading the CSV file
df = pd.read_csv("employees.csv")

#ensuring numeric values in age and salary columns
df["age"] = pd.to_numeric(df["age"],  errors = 'coerce')
df["salary"] = pd.to_numeric(df["salary"], errors  = 'coerce')

#Removing duplicates
# Additionally striping (Ran into issues with removing duplicates due to hidden spaces)
df["department"] = df["department"].str.strip().str.title()
df["name"] = df["name"].str.strip()
df_cleaned = df.drop_duplicates(subset=["name", "department", "age", "salary"])

# Show only duplicates
duplicates = df[df.duplicated(subset=["name", "department", "id"], keep=False)]
print(duplicates)

#Filling missing values in age column
mean_age  = df["age"].mean(skipna = True)
if pd.notna(mean_age):
    df["age"]  = df["age"].fillna(round(mean_age))

#Generating a report
#1. Average age of  employees
#2. Employees perdepartment
#3. Top 3 Salaries (Name, department, salary)

avg_age = df["age"].mean()

per_dept = (
    df.groupby("department")["id"].count()
        .sort_values(ascending =  False)
    )

top3 = df.nlargest(3, "salary")[["name",  "department", "salary"]]

#Printing the report

print("=== Employee Data Report ===")
print(f"Avergeage: {avg_age:.1f}\n")
print("Employeers per department:")
print(per_dept.to_string(), "\n")
print("Top 3 Salaries:")
print(top3.to_string(index = False))

#Saving the cleanded data to CSV file

df.to_csv("cleaned_employees.csv", index = False)
