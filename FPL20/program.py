import pandas as pd

n = int(input("Enter the number of students: "))
records = []

# Take student records from the user
for i in range(n):
    name, marks, attendance = input("Enter name, marks and attendance: ").split()
    records.append([name, int(marks), float(attendance)])

# Create a DataFrame
df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

# Filter eligible students
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by marks in descending order and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"], ascending=[False, True]
)

# Display the results
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Students:", len(eligible))