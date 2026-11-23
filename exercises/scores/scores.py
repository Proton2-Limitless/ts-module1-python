#Read scores.csv(name,score) and print the mean,median,top and bottom student. Use csv.DictReader and statistics
import csv
import statistics
def scores():
    """
    Function to calculate and return scores.
    """
    # Placeholder for score calculation logic
    students = []
    with open('scores.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)

    # Calculate statistics
    scores = [int(student['score']) for student in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)

    # Find top and bottom students
    top_student = max(students, key=lambda x: int(x['score']))
    bottom_student = min(students, key=lambda x: int(x['score']))

    # Print results
    print(f"Mean score: {mean_score}")
    print(f"Median score: {median_score}")
    print(f"Top student: {top_student['name']} with score {top_student['score']}")
    print(f"Bottom student: {bottom_student['name']} with score {bottom_student['score']}")

scores()