# Problem Statement and KPI Definitions

## Problem statement
Educational institutions often maintain marks and attendance in separate files. Manual consolidation makes it difficult to identify students who need academic support, monitor attendance compliance, and summarize class performance. This project combines student, marks, and attendance data into a single analytical workflow and presents key findings through a Power BI dashboard.

## Users
Faculty members, academic coordinators, and education administrators.

## KPIs
- Total Students: distinct count of Student_ID.
- Average Marks: average of valid (non-missing) marks.
- Pass Rate: passed subject records divided by all valid pass/fail subject records, multiplied by 100.
- Attendance Percentage: attended classes divided by total classes, multiplied by 100.
- Low Attendance Count: distinct students whose average subject attendance is below 75%.
- Topper: student(s) with the highest average marks; ties share rank.
- Absent Count: records with missing marks, shown separately from zero marks.

## Assumptions
Pass mark is 40/100. Attendance threshold is 75%. Missing marks represent absence for this demonstration and are excluded from average marks.
