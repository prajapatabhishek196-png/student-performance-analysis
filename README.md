# Student Performance Analysis System

A beginner-friendly Python dashboard for exploring marks, attendance, and study hours.

## Features
- Upload a CSV file or use the included illustrative sample data.
- Calculate average marks and attendance.
- Display subject averages, attendance distribution, and study-hours comparison.
- View the underlying student records.

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. In the terminal, run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## CSV format
The uploaded CSV must contain these columns:
`Student, Math, Science, English, Attendance, Study_Hours`

## Important
The included dataset is synthetic sample data for demonstration. Replace it with data you have permission to use before presenting real-world findings.
