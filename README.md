# ts-module1-python

Python Module 1 exercises and gradebook project.

## Structure

```text
ts-module1-python/
├── README.md
├── exercises/
│   ├── indoor/indoor.py
│   ├── tip/tip.py
│   ├── bank/bank.py
│   ├── coke/coke.py
│   ├── fuel/fuel.py
│   ├── lines/lines.py
│   └── scores/
│       ├── scores.py
│       └── scores.csv
└── gradebook/
    ├── gradebook.py
    ├── students.csv
    └── report.txt
```

## Usage

Run the gradebook script from the `gradebook/` directory with a `.csv` file:

```bash
cd gradebook
python3 gradebook.py students.csv
```

This generates `gradebook/report.txt` containing each student's letter grade, any skipped invalid score entries, and summary statistics (mean, median, highest, and lowest).
