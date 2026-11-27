# Insights Summary Template

Run `python python/data_cleaning.py` first, then use the generated CSVs to fill in the exact figures.

1. Class average marks: calculate the mean of `Average_Marks` in `dataset/student_summary.csv`.
2. Pass rate: count Pass records divided by valid Pass + Fail records in `dataset/student_subject_analysis.csv`.
3. Topper(s): filter the minimum `Rank` in `dataset/student_summary.csv`.
4. Low attendance: use `dataset/low_attendance_students.csv`; threshold is below 75%.
5. Subject performance: group `student_subject_analysis.csv` by Subject and calculate mean Marks.
6. Data quality: review `documentation/data_quality_report.csv`.

Do not report illustrative values as real results. All sample data is synthetic.
