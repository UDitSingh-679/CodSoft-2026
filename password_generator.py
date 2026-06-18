import random
import string

def main():
    print("--- Password Generator ---")
    
    length_str = input("Enter the desired length for your password: ")
    
    if not length_str.isdigit():
        print("Please enter a valid number.")
        return
        
    length = int(length_str)
    
    if length <= 0:
        print("Password length needs to be greater than zero.")
        return
        
    print("\nSelect complexity level:")
    print("1: Letters only")
    print("2: Letters and numbers")
    print("3: Letters, numbers, and symbols")
    
    choice = input("Enter your choice (1, 2, or 3): ")
    
    characters = string.ascii_letters
    
    if choice == '2':
        characters += string.digits
    elif choice == '3':
        characters += string.digits + string.punctuation
    elif choice != '1':
        print("Invalid choice. Defaulting to level 3 complexity.")
        characters += string.digits + string.punctuation
        
    # create the random password
    password = ""
    for _ in range(length):
        password += random.choice(characters)
        
    print("\nYour generated password is:")
    print(password)

if __name__ == "__main__":
    main()
