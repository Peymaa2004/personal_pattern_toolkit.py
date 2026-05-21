#Task 5: Stack-Based Bracket Checker

def check_balanced_brackets(expression):
    stack = []
    matching = {')': '(', ']': '[', '}': '{'}
    for ch in expression:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != matching[ch]:
                return False
    return len(stack) == 0

expr = "([[]]"
print("Balanced:", check_balanced_brackets(expr))