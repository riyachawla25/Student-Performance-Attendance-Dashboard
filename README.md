# Student Performance and Attendance Dashboard

## Project objective
Analyze student marks and attendance to identify academic performance, toppers, pass rate, absent marks, and students below the 75% attendance threshold.

## Tools
- Python (Pandas, NumPy) for data cleaning and merging
- Oracle SQL / PL/SQL for relational storage, queries, and grade procedure
- Power BI Desktop for interactive visual reporting

## Dataset
- `dataset/students.csv`: one row per student
- `dataset/marks.csv`: one row per student-subject
- `dataset/attendance.csv`: one row per student-subject
- `python/data_cleaning.py`: merges and prepares analysis outputs

## Run Python
From the project root:
```bash
pip install pandas numpy
python python/data_cleaning.py
```

## Business rules
- Pass mark: 40/100
- Attendance warning threshold: below 75%
- Grades: A+ >=90, A >=80, B >=70, C >=60, D >=40, F <40
- Missing mark is treated as Absent (AB), not automatically as zero.
- Rank uses competition ranking; equal averages receive equal rank.
- Average marks exclude absent values.

## Power BI suggested pages
1. Overview: student count, average marks, pass rate, low-attendance count, subject average.
2. Performance: student ranking table, grade distribution, subject comparison.
3. Attendance: average attendance, low-attendance table, attendance by subject.

## Limitations
The included dataset is synthetic and intended for demonstration. Replace it with verified institutional data before making real student decisions. Oracle scripts are supplied but must be executed in an Oracle environment. A `.pbix` file must be created and saved in Power BI Desktop.
