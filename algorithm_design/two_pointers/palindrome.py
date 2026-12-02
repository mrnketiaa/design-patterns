# Given a string determine if it is a palindrome. A palindrome is a string that reads the same forwards and backwards.

# input: string
# output: boolean (True if the string is a palindrome, False otherwise)

def is_palindrome(s):
    i = 0
    j = len(s) - 1 

    # ama 
    # madam 

    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1

    return True


if __name__ == "__main__":
    s = "madam"
    print(is_palindrome(s)) # True

    s = "ama"
    print(is_palindrome(s)) # True

    s = "hello"
    print(is_palindrome(s)) # False h