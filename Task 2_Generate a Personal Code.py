#Task 2: Generate a Personal Code

def generate_personal_code(student_id, keyword):
    first = keyword[0].upper()
    last = keyword[-1].upper()
    return f"{first}-{student_id}-{last}"

code = generate_personal_code("02230100", "Peyma")
print(code)