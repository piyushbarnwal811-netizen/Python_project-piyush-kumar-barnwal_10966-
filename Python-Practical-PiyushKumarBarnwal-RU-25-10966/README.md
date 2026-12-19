# Python Programming Practical Assignment

- **Name:** Piyush Kumar Barnwal
- **Roll Number:** RU-25-10966
- **Repository Name:** `Python-Practical-PiyushKumarBarnwal-RU-25-10966`
- **Attempted Questions:** 2 per Unit (10 Total, 10 Marks)

## Attempted Programs Summary

| Unit | Unit Title | Question Numbers | Files |
| :--- | :--- | :--- | :--- |
| **Unit 1** | Python Fundamentals, Strings & Tuples | **1.1, 1.2** | `Unit_1/q1_1_number_theory_suite.py`, `Unit_1/q1_2_text_forensics_password.py` |
| **Unit 2** | Python Collections, Modules & Functions | **2.1, 2.3** | `Unit_2/billing_utils.py`, `Unit_2/q2_1_retail_billing.py`, `Unit_2/q2_3_scientific_calculator.py` |
| **Unit 3** | Object-Oriented Programming in Python | **3.1, 3.2** | `Unit_3/q3_1_banking_app.py`, `Unit_3/q3_2_university_payroll.py` |
| **Unit 4** | File Handling & Introduction to NumPy | **4.1, 4.2** | `Unit_4/q4_1_log_analyzer.py`, `Unit_4/q4_2_etl_pipeline.py` (+ generated `.log`, `.txt`, `.csv`, `.json`, `.xml`, `.html`) |
| **Unit 5** | Data Manipulation & Visualization using Pandas & Matplotlib | **5.2, 5.3** | `Unit_5/q5_2_student_performance_charts.py`, `Unit_5/q5_3_executive_dashboard.py` (+ generated `.csv` and `.png` charts) |

## Folder Structure

```text
Python-Practical-PiyushKumarBarnwal-RU-25-10966/
├── README.md
├── Unit_1/
│   ├── q1_1_number_theory_suite.py
│   └── q1_2_text_forensics_password.py
├── Unit_2/
│   ├── billing_utils.py
│   ├── q2_1_retail_billing.py
│   └── q2_3_scientific_calculator.py
├── Unit_3/
│   ├── q3_1_banking_app.py
│   └── q3_2_university_payroll.py
├── Unit_4/
│   ├── q4_1_log_analyzer.py
│   ├── q4_2_etl_pipeline.py
│   ├── server.log
│   ├── report.txt
│   ├── audit.txt
│   ├── students.csv
│   ├── cleaned_students.json
│   ├── cleaned_students.xml
│   └── students_report.html
└── Unit_5/
    ├── q5_2_student_performance_charts.py
    ├── q5_3_executive_dashboard.py
    ├── student_performance.csv
    ├── subject_averages_bar.png
    ├── grade_distribution_pie.png
    ├── percentage_histogram.png
    ├── business_metrics_12m.csv
    └── dashboard.png
```

## How to Run

Each script is standalone (except `Unit_2/q2_1_retail_billing.py`, which imports `Unit_2/billing_utils.py` from the same folder). Run any program using Python 3:

```bash
python Unit_1/q1_1_number_theory_suite.py
python Unit_4/q4_1_log_analyzer.py
python Unit_5/q5_3_executive_dashboard.py
```

Unit 5 requires `numpy`, `pandas`, and `matplotlib`:

```bash
pip install numpy pandas matplotlib
```
