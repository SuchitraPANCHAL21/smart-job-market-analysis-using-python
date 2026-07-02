import pandas as pd

df = pd.read_csv("job_dataset.csv")


print(df.head())
print(df.describe())

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("job_dataset.csv")

# Show first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Basic information
print("\nDataset Info:")
print(df.info())

# Salary statistics
print("\nSalary Statistics:")
print(df.describe())

# -------- Graph 1 --------
# Jobs by Location
plt.figure()
sns.countplot(x="Location", data=df)
plt.title("Number of Jobs by Location")
plt.xticks(rotation=45)
plt.show()

# -------- Graph 2 --------
# Jobs by Experience Level
plt.figure()
sns.countplot(x="Experience_Level", data=df)
plt.title("Jobs by Experience Level")
plt.show()

# -------- Graph 3 --------
# Salary Distribution
plt.figure()
sns.histplot(df["Salary_INR"], bins=10)
plt.title("Salary Distribution")
plt.show()

# -------- Graph 4 --------
# Skills Demand
plt.figure()
sns.countplot(x="Skill", data=df)
plt.title("Most Demanded Skills")
plt.xticks(rotation=45)
plt.show()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("job_dataset.csv")

print("Dataset Preview:")
print(df.head())

# Graph 1: Jobs by Location
plt.figure()
sns.countplot(x="Location", data=df)
plt.title("Number of Jobs by Location")
plt.xticks(rotation=45)
plt.savefig("jobs_by_location.png")
plt.show()

# Graph 2: Experience Level
plt.figure()
sns.countplot(x="Experience_Level", data=df)
plt.title("Jobs by Experience Level")
plt.savefig("experience_level.png")
plt.show()

# Graph 3: Salary Distribution
plt.figure()
sns.histplot(df["Salary_INR"], bins=10)
plt.title("Salary Distribution")
plt.savefig("salary_distribution.png")
plt.show()

# Graph 4: Skills Demand
plt.figure()
sns.countplot(x="Skill", data=df)
plt.title("Most Demanded Skills")
plt.xticks(rotation=45)
plt.savefig("skills_demand.png")
plt.show()

# Remove duplicate rows
df = df.drop_duplicates()

# Check missing values
print("Missing values:")
print(df.isnull().sum())

# Fill missing values if any
df = df.fillna("Not Specified")

print("Data cleaned successfully")

print("\nTop Job Roles:")

job_counts = df["Job_Title"].value_counts()
print(job_counts)

print("\nTop Paying Jobs:")

salary_analysis = df.groupby("Job_Title")["Salary_INR"].mean().sort_values(ascending=False)

print(salary_analysis)

df.to_csv("cleaned_job_dataset.csv", index=False)

print("Cleaned dataset saved")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("job_dataset_large.csv")

print("Dataset shape:")
print(df.shape)

print("\nDataset info:")
print(df.info())

print("\nTop Job Roles:")
print(df["Job_Title"].value_counts())

print("\nJobs by Location:")
print(df["Location"].value_counts())

print("\nTop Skills:")
print(df["Skill"].value_counts())

print("\nAverage Salary by Job Title:")
print(df.groupby("Job_Title")["Salary_INR"].mean().sort_values(ascending=False))

plt.figure(figsize=(8,5))
sns.countplot(x="Job_Title", data=df)
plt.xticks(rotation=45)
plt.title("Job Demand by Role")
plt.show()

plt.figure(figsize=(8,5))
sns.countplot(x="Location", data=df)
plt.xticks(rotation=45)
plt.title("Jobs by Location")
plt.show()


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("job_dataset_large.csv")

print("Dataset Shape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())


print("\nMost Demanded Jobs:")

job_counts = df["Job_Title"].value_counts()

print(job_counts)

print("\nJobs by Location:")

location_counts = df["Location"].value_counts()

print(location_counts)

print("\nTop Skills:")

skill_counts = df["Skill"].value_counts()

print(skill_counts)


print("\nAverage Salary by Job Title:")

salary_analysis = df.groupby("Job_Title")["Salary_INR"].mean()

print(salary_analysis)


plt.figure(figsize=(8,5))
sns.countplot(x="Job_Title", data=df)
plt.xticks(rotation=45)
plt.title("Job Demand by Role")
plt.show()

print("\nCorrelation Matrix:")

correlation = df.corr(numeric_only=True)
print(correlation)


plt.figure(figsize=(6,4))
sns.heatmap(correlation, annot=True)
plt.title("Correlation Heatmap")
plt.show()


plt.figure()
sns.boxplot(x="Experience_Level", y="Salary_INR", data=df)
plt.title("Salary by Experience Level")
plt.show()


top_jobs = df.groupby("Job_Title")["Salary_INR"].mean().sort_values(ascending=False).head(5)
#display top 5 high paying jobs
print("\nTop 5 High Paying Jobs:")
print(top_jobs)


top_jobs.to_csv("top_paying_jobs.csv")


plt.figure()
sns.histplot(df["Salary_INR"], bins=20)
plt.title("Salary Distribution")
plt.show()
#graph to display job locations 
plt.figure()
sns.countplot(x="Location", data=df)
plt.xticks(rotation=45)
plt.title("Jobs by Location")
plt.show()

#graph to display top skills
plt.figure()
sns.countplot(x="Skill", data=df)
plt.xticks(rotation=45)
plt.title("Top Skills Demand")
plt.show()

#graph to display experience level distribution
plt.figure()
sns.countplot(x="Experience_Level", data=df)
plt.title("Experience Level Distribution")
plt.show()

#graph to show salary by job role
plt.figure()
sns.boxplot(x="Job_Title", y="Salary_INR", data=df)
plt.xticks(rotation=45)
plt.title("Salary by Job Role")
plt.show()
##graph to show jobs locations
plt.figure()
sns.countplot(x="Location", data=df)
plt.xticks(rotation=45)
plt.title("Jobs by Location")
plt.savefig("jobs_by_location.png")
plt.close()

plt.figure()
sns.countplot(x="Location", data=df, color="pink")
plt.title("Jobs by Location")
plt.savefig("jobs_by_location.png")
plt.close()

sns.histplot(df["Salary_INR"], bins=20, color="yellow")
sns.countplot(x="Skill", data=df, palette="Greens")
sns.countplot(x="Experience_Level", data=df, palette="pastel")
sns.boxplot(x="Job_Title", y="Salary_INR", data=df, palette="cool")
top_jobs = df["Job_Title"].value_counts().head(5)

top_jobs.plot(kind="bar", color="orange")
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")

import seaborn as sns
import matplotlib.pyplot as plt
colors = ['pink', 'yellow', 'green', 'red', 'purple', 'orange', 'black']
sns.countplot(x='Location', data=df, palette=colors)
plt.title("Jobs by Location")
plt.xticks(rotation=45)
plt.show()