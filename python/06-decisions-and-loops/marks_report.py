def grade(mark):
    if mark < 0 or mark > 100:
        return "Invalid"
    if mark >= 75:
        return "A"
    if mark >= 50:
        return "Pass"
    return "Try again"


def count_passes(marks):
    passes = 0
    for mark in marks:
        if 50 <= mark <= 100:
            passes += 1
    return passes


def countdown(start):
    numbers = []
    while start > 0:
        numbers.append(start)
        start -= 1
    return numbers


if __name__ == "__main__":
    marks = [82, 45, 67, 30, 91]
    for mark in marks:
        print(mark, grade(mark))
    print("Passes:", count_passes(marks))
    print("Countdown:", countdown(3))
