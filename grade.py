def to_grade(score):
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

def average(scores):
    if not scores:
        return 0
    return round(sum(scores) / len(scores), 2)

def is_pass(score):
    return score >= 50


if __name__ == "__main__":
    sample_scores = [80, 75, 79]
    avg = average(sample_scores)
    print(f"Average: {avg}")
    print(f"Grade: {to_grade(avg)}")