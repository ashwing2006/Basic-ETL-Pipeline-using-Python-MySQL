import pandas as pd
import mysql.connector

# 1. Read CSV
df = pd.read_csv("data/students.csv")

# 2. Clean Data (fill missing marks with average)
avg_marks = df['marks'].mean()
df['marks'] = df['marks'].fillna(avg_marks).astype(int)

# 3. Add Grade Column
def get_grade(marks):
    if marks >= 85:
        return 'A'
    elif marks >= 70:
        return 'B'
    elif marks >= 50:
        return 'C'
    else:
        return 'D'

df['grade'] = df['marks'].apply(get_grade)

print("Transformed Data:")
print(df)

# 4. Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ashwineh1627k",
    database="data_engineer_project1"
)

cursor = conn.cursor()

# 5. Insert into MySQL
for _, row in df.iterrows():
    sql = "INSERT INTO students (student_id, name, dept, marks, grade) VALUES (%s, %s, %s, %s, %s)"
    values = (int(row['student_id']), row['name'], row['dept'], int(row['marks']), row['grade'])
    cursor.execute(sql, values)

conn.commit()
print("Data successfully loaded into MySQL!")

cursor.close()
conn.close()
