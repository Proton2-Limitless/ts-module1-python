import csv
import statistics
import sys


def get_filename():
    """Validate command-line arguments and return the CSV filename."""
    if len(sys.argv) < 2:
        print("Error: No file provided. Usage: python gradebook.py <file.csv>")
        sys.exit(1)
    if len(sys.argv) > 2:
        print("Error: Too many arguments. Please provide only one .csv file.")
        sys.exit(1)

    filename = sys.argv[1]
    if not filename.lower().endswith(".csv"):
        print("Error: File must end with .csv.")
        sys.exit(1)

    return filename


def letter(score):
    """Return the letter grade for a numeric score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def load_students(filename):
    """Read student records from a CSV file into a list of dicts and skipped messages."""
    students = []
    skipped = []

    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = (row.get("name") or "Unknown").strip()
                try:
                    score = int(row["score"])
                    students.append({
                        "name": name,
                        "course": (row.get("course") or "").strip(),
                        "score": score,
                        "grade": letter(score),
                    })
                except (ValueError, TypeError, KeyError):
                    bad_score = row.get("score")
                    skipped.append(f"Skipping {name}: score {bad_score} is not a number")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)
    except (OSError, csv.Error) as e:
        print(f"Error reading '{filename}': {e}")
        sys.exit(1)

    return students, skipped


def calculate_stats(students):
    """Compute mean, median, highest, and lowest student statistics."""
    scores = [student["score"] for student in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)
    top_student = max(students, key=lambda x: x["score"])
    bottom_student = min(students, key=lambda x: x["score"])

    return {
        "mean": mean_score,
        "median": median_score,
        "highest": top_student,
        "lowest": bottom_student,
    }


def write_report(students, skipped, stats, output_file="report.txt"):
    """Write student grades, skipped rows, and summary statistics to a report file."""
    try:
        with open(output_file, "w") as write:
            for student in students:
                write.write(f"{student['name']}: {student['grade']} ({student['score']})\n")
            for msg in skipped:
                write.write(f"{msg}\n")
            write.write(f"Mean: {stats['mean']}\n")
            write.write(f"Median: {stats['median']}\n")
            write.write(f"Highest: {stats['highest']['name']} with score {stats['highest']['score']}\n")
            write.write(f"Lowest: {stats['lowest']['name']} with score {stats['lowest']['score']}\n")
    except OSError as e:
        print(f"Error writing '{output_file}': {e}")
        sys.exit(1)


def main():
    """Run the gradebook CLI."""
    filename = get_filename()
    students, skipped = load_students(filename)
    if not students:
        for msg in skipped:
            print(msg)
        print("Error: No valid student scores found.")
        sys.exit(1)

    stats = calculate_stats(students)
    write_report(students, skipped, stats)


if __name__ == "__main__":
    main()
