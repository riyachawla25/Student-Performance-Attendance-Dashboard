-- Run in Oracle SQL / Oracle Live SQL.
-- If rerunning, drop child tables before parent tables.

CREATE TABLE students (
  student_id NUMBER PRIMARY KEY,
  student_name VARCHAR2(100) NOT NULL,
  branch VARCHAR2(20),
  section_name VARCHAR2(20)
);

CREATE TABLE marks (
  student_id NUMBER REFERENCES students(student_id),
  subject_name VARCHAR2(50),
  marks_obtained NUMBER(5,2),
  CONSTRAINT pk_marks PRIMARY KEY (student_id, subject_name),
  CONSTRAINT chk_marks_range CHECK (marks_obtained BETWEEN 0 AND 100)
);

CREATE TABLE attendance (
  student_id NUMBER REFERENCES students(student_id),
  subject_name VARCHAR2(50),
  total_classes NUMBER NOT NULL,
  attended NUMBER NOT NULL,
  CONSTRAINT pk_attendance PRIMARY KEY (student_id, subject_name),
  CONSTRAINT chk_attendance CHECK (attended BETWEEN 0 AND total_classes)
);

-- Import CSV data using your SQL tool's import/data loading feature.
-- For absent marks, insert NULL, not 0.

CREATE OR REPLACE PROCEDURE assign_grade(
  p_marks IN NUMBER,
  p_grade OUT VARCHAR2
) AS
BEGIN
  IF p_marks IS NULL THEN p_grade := 'AB';
  ELSIF p_marks < 0 OR p_marks > 100 THEN p_grade := 'INVALID';
  ELSIF p_marks >= 90 THEN p_grade := 'A+';
  ELSIF p_marks >= 80 THEN p_grade := 'A';
  ELSIF p_marks >= 70 THEN p_grade := 'B';
  ELSIF p_marks >= 60 THEN p_grade := 'C';
  ELSIF p_marks >= 40 THEN p_grade := 'D';
  ELSE p_grade := 'F';
  END IF;
END;
/

-- Subject-wise results and attendance
CREATE OR REPLACE VIEW student_subject_view AS
SELECT s.student_id, s.student_name, s.branch, s.section_name,
       m.subject_name, m.marks_obtained,
       CASE WHEN m.marks_obtained IS NULL THEN 'Absent'
            WHEN m.marks_obtained >= 40 THEN 'Pass' ELSE 'Fail' END AS result,
       ROUND(a.attended * 100 / NULLIF(a.total_classes,0), 2) AS attendance_pct
FROM students s
JOIN marks m ON s.student_id = m.student_id
JOIN attendance a ON a.student_id = m.student_id
                 AND a.subject_name = m.subject_name;

-- Top students by average marks; RANK preserves ties
SELECT student_id, student_name, ROUND(AVG(marks_obtained),2) AS average_marks,
       RANK() OVER (ORDER BY AVG(marks_obtained) DESC) AS student_rank
FROM student_subject_view
GROUP BY student_id, student_name
ORDER BY student_rank;

-- Low attendance (threshold: below 75%)
SELECT student_id, student_name, subject_name, attendance_pct
FROM student_subject_view
WHERE attendance_pct < 75
ORDER BY attendance_pct;

-- Class pass rate across non-absent marks
SELECT ROUND(
  100 * SUM(CASE WHEN result='Pass' THEN 1 ELSE 0 END) /
  NULLIF(SUM(CASE WHEN result IN ('Pass','Fail') THEN 1 ELSE 0 END),0), 2
) AS pass_percentage
FROM student_subject_view;

-- Subject averages
SELECT subject_name, ROUND(AVG(marks_obtained),2) AS average_marks
FROM student_subject_view
GROUP BY subject_name
ORDER BY average_marks DESC;
