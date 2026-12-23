"""Student marks entry helper used as sample source code."""


def total(marks):
    """Return the total of a student's subject marks."""
    return sum(marks.values())


def percentage(marks, max_per_subject=100):
    """Return the percentage for a student's subject marks."""
    return round(total(marks) / (len(marks) * max_per_subject) * 100, 2)


def grade(percent):
    """Return a simple grade for a percentage."""
    if percent >= 90:
        return "A+"
    if percent >= 75:
        return "A"
    if percent >= 60:
        return "B"
    if percent >= 40:
        return "C"
    return "F"


if __name__ == "__main__":
    student = {"maths": 92, "science": 88, "english": 85}
    print("Total:", total(student))
    print("Percentage:", percentage(student))
    print("Grade:", grade(percentage(student)))
