def check_brackets(expression: str) -> bool:
    stack = []
    
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack:
                return False  
            if stack[-1] != pairs[char]:
                return False  
            stack.pop()

    return len(stack) == 0


def main():
    print("=== BRACKET SYMMETRY CHECKER (using stack) ===")
    user_input = input("Enter an expression: ")

    if check_brackets(user_input):
        print("✓ Symmetric")
    else:
        print("✗ Not symmetric")


if __name__ == "__main__":
    main()
