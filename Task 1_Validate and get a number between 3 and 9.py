#Task 1: Input and Validation

def get_valid_number():
    while True:
        try:
            num = int(input("Enter a number between 3 and 9: "))
            if 3 <= num <= 9:
                return num
            print("Invalid. Enter 3–9.")
        except ValueError:
            print("Invalid input.")

# Your input
student_id = "02230100"
full_name = "Pema K Rinchen"
keyword = "Peyma"
number = get_valid_number()  
bracket_expr = "([[]]"  
def print_number_pattern(num):
    print("Number Pattern:")
    for i in range(1, num + 1):
        print(' '.join(str(x) for x in range(1, i + 1)))

print_number_pattern(6)


