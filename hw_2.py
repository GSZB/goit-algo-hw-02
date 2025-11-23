from collections import deque

def is_palindrome(text: str) -> bool:
    normalized = "".join(char.lower() for char in text if not char.isspace())

    d = deque(normalized)

    while len(d) > 1:
        left = d.popleft()
        right = d.pop()
        if left != right:
            return False

    return True


def main():
    print("=== PALINDROME CHECKER (using deque) ===")
    user_input = input("Enter a string: ")

    if is_palindrome(user_input):
        print("✓ The string IS a palindrome.")
    else:
        print("✗ The string is NOT a palindrome.")


if __name__ == "__main__":
    main()
