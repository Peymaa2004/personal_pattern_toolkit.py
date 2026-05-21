#Task 7: Number Pattern Using Loops

def print_number_pattern(num):
    print("Number Pattern:")
    for i in range(1, num + 1):
        print(' '.join(str(x) for x in range(1, i + 1)))

print_number_pattern(6)