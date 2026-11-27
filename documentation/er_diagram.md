# ER / Star Schema (Mermaid)

```mermaid
erDiagram
    STUDENTS ||--o{ MARKS : receives
    STUDENTS ||--o{ ATTENDANCE : has
    STUDENTS {
      int student_id PK
      string student_name
      string branch
      string section_name
    }
    MARKS {
      int student_id FK
      string subject_name
      decimal marks_obtained
    }
    ATTENDANCE {
      int student_id FK
      string subject_name
      int total_classes
      int attended
    }
```

The student table is the student dimension; marks and attendance are separate fact-like tables at student-subject grain.
