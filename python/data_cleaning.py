from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset"
OUT = ROOT / "documentation"

students = pd.read_csv(DATA / "students.csv")
marks = pd.read_csv(DATA / "marks.csv")
attendance = pd.read_csv(DATA / "attendance.csv")

# Basic data-quality checks
print("Duplicate student IDs:", students["Student_ID"].duplicated().sum())
print("Duplicate mark keys:", marks.duplicated(["Student_ID", "Subject"]).sum())
print("Missing marks:", marks["Marks"].isna().sum())

# Merge marks and attendance at student-subject level
detail = students.merge(marks, on="Student_ID", how="left")
detail = detail.merge(attendance, on=["Student_ID", "Subject"], how="left")
detail["Attendance_Percentage"] = (
    detail["Attended"] / detail["Total_Classes"] * 100
).round(2)

# Keep missing marks as missing; do not silently turn absent into zero
detail["Result"] = np.where(detail["Marks"].isna(), "Absent",
                    np.where(detail["Marks"] >= 40, "Pass", "Fail"))
detail["Grade"] = np.select(
    [detail["Marks"].isna(), detail["Marks"] >= 90, detail["Marks"] >= 80,
     detail["Marks"] >= 70, detail["Marks"] >= 60, detail["Marks"] >= 40],
    ["AB", "A+", "A", "B", "C", "D"], default="F"
)

detail.to_csv(DATA / "student_subject_analysis.csv", index=False)

# Student-level summary. Average excludes absent marks.
summary = detail.groupby(["Student_ID", "Name", "Branch", "Section"], as_index=False).agg(
    Average_Marks=("Marks", "mean"),
    Subjects_Passed=("Result", lambda x: (x == "Pass").sum()),
    Subjects_Failed=("Result", lambda x: (x == "Fail").sum()),
    Absent_Count=("Result", lambda x: (x == "Absent").sum()),
    Average_Attendance=("Attendance_Percentage", "mean")
)
summary["Average_Marks"] = summary["Average_Marks"].round(2)
summary["Average_Attendance"] = summary["Average_Attendance"].round(2)
summary["Overall_Result"] = np.where(summary["Subjects_Failed"] > 0, "Needs Review", "Pass")
summary["Rank"] = summary["Average_Marks"].rank(method="min", ascending=False).astype("Int64")
summary["Attendance_Status"] = np.where(summary["Average_Attendance"] < 75, "Low", "OK")
summary.to_csv(DATA / "student_summary.csv", index=False)

low_attendance = summary[summary["Average_Attendance"] < 75].sort_values("Average_Attendance")
low_attendance.to_csv(DATA / "low_attendance_students.csv", index=False)

# Hand-check sample: first 20 student-subject records with grade for manual validation
detail.head(20)[["Student_ID", "Name", "Subject", "Marks", "Grade", "Attendance_Percentage"]].to_csv(
    OUT / "hand_check_first_20_records.csv", index=False
)

quality = [
    ["Students", len(students), students["Student_ID"].isna().sum(), students["Student_ID"].duplicated().sum()],
    ["Marks", len(marks), marks["Student_ID"].isna().sum() + marks["Subject"].isna().sum(), marks.duplicated(["Student_ID","Subject"]).sum()],
    ["Attendance", len(attendance), attendance.isna().sum().sum(), attendance.duplicated(["Student_ID","Subject"]).sum()],
]
pd.DataFrame(quality, columns=["Dataset","Rows","Missing_Key_Values","Duplicate_Keys"]).to_csv(
    OUT / "data_quality_report.csv", index=False
)

print("Cleaning and analysis complete.")
print("Student-subject rows:", len(detail))
print("Student summary rows:", len(summary))
print("Low-attendance students:", len(low_attendance))
print("Files saved in dataset/ and documentation/")
