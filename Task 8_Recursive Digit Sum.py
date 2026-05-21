#Task 8: Recursive Digit Sum

def recursive_digit_sum(student_id):
    if not student_id:
        return 0
    return int(student_id[0]) + recursive_digit_sum(student_id[1:])

total = recursive_digit_sum("02230100")
print(total)