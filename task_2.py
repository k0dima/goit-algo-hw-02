from collections import deque


def is_palindrome(s: str) -> bool:
    s = deque(s)

    while s and len(s) > 1:
        if s.pop().lower() != s.popleft().lower():
            return False

    return True


def print_palindrome(s: str) -> str:

    print(
        f"{s} is Palindrome" if is_palindrome(s) else f"{s} is Not a palindrome")


if __name__ == "__main__":
    print_palindrome("madam")
    print_palindrome("radar")
    print_palindrome("hello")
    print_palindrome("level")
    print_palindrome("noon")
    print_palindrome("madam")
    print_palindrome("radar")
    print_palindrome("hello")
    print_palindrome("level")
    print_palindrome("noon")
