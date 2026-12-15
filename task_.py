import pandas as pd
df=pd.read_csv('student_dataset - Student Records.csv')
print("First 10 rows of the dataset:")
print(df.head(10))
print("Number of rows and columns in the dataset:")
print(df.shape)
print("Number of missing values in each column:")
print(df.isnull().sum())
print("Number of duplicate rows in the dataset:")
print(df.duplicated())

print("Low attendance students:")
#low attendence sudents
df['Attendance (%)'] = (
    df['Attendance (%)']
    .str.replace('%', '', regex=False)
    .astype(float)
)
low_attendance = df[df['Attendance (%)'] < 70]

print(low_attendance[['Name', 'Department', 'Attendance (%)']])

print("Top 10 students in each department:")
# Find top 10 students in each department
top_10 = (
    df.sort_values('Internal Mark (100)', ascending=False)
      .groupby('Department')
      .head(10)
)

print(top_10[['Name', 'Department', 'Internal Mark (100)']])

print("Department-wise average internal marks: ")
# Calculate department-wise average internal marks
average_marks = df.groupby('Department')['Internal Mark (100)'].mean()

print(average_marks)

print("Department-wise average attendance: ")
# Calculate department-wise average attendance
avg_attendance = df.groupby('Department')['Attendance (%)'].mean()

print("Department-wise average attendance:")
# Find department with highest average attendance
top_department = avg_attendance.idxmax()

print("Department with highest average attendance:", top_department)
print("Average attendance:", avg_attendance.max())

print("Correlation between study hours and internal marks:")
# Calculate correlation
correlation = df['Study Hours'].corr(df['Internal Mark (100)'])

print("Correlation:", correlation)

print("Students with high attendance but low marks:")
# Find students with high attendance but low marks
students = df[
    (df['Attendance (%)'] >= 85) &
    (df['Internal Mark (100)'] < 60)
]

print(students[['Name', 'Department', 'Attendance (%)',
                'Internal Mark (100)']])

print("Students with more than 2 backlogs:")

# Find students with more than 2 backlogs
backlog_students = df[df['Backlogs'] > 2]

print(backlog_students[['Name', 'Department', 'Backlogs']])

print("placement_percentage: ")
#placement percentege 
placement_percentage = (
    df.groupby('Department')['Placement Status']
      .apply(lambda x: (x == 'Placed').sum() / len(x) * 100)
      .round(2)
)

print(placement_percentage)