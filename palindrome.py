def is_palindrome( word ):
    """
    Determines whether a string is a palindrome. Takes as input
    a string and return True if the string is a palindrome and 
    False if it is not. 
    """
    # Replace this comment with your solution.
    

def main():
    print("This program determines if a string is a palindrome.")
    word = input("Please enter the string you want to test: ")
    if is_palindrome(word):
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")

if __name__ == "__main__":
    main()
    