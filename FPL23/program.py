
import pandas as pd
from pathlib import Path

folder = Path(__file__).parent

n = int(input("Enter the number of students: "))
records = []

# Take student records
for i in range(n):
    name, m1, m2, m3, attendance = input(
        "Enter name, three marks and attendance: "
    ).split()

    records.append([
        name, float(m1), float(m2),
        float(m3), float(attendance)
    ])

# Create DataFrame
df = pd.DataFrame(records, columns=[
    "Name", "Mark1", "Mark2", "Mark3", "Attendance"
])

# Calculate individual averages
df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

# Determine Pass or Fail
passed = (
    (df["Mark1"] >= 40) &
    (df["Mark2"] >= 40) &
    (df["Mark3"] >= 40) &
    (df["Attendance"] >= 75)
)

df["Result"] = passed.map({True: "Pass", False: "Fail"})

# Calculate class average and topper
class_average = df["Average"].mean()
topper = df.loc[df["Average"].idxmax()]
pass_count = passed.sum()

# Find failed students
failed = df[df["Result"] == "Fail"]["Name"].tolist()

# Display report
print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper['Name']} {topper['Average']:.2f}")
print("Passed Students:", pass_count)

if failed:
    print("Failed Students:", ", ".join(failed))
else:
    print("Failed Students: None")

# Save student report
df.to_csv(folder / "student_report.csv",
          index=False, float_format="%.2f")
