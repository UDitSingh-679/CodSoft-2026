import random

def main():
    print("Welcome to Rock, Paper, Scissors!")
    
    user_score = 0
    comp_score = 0
    options = ['rock', 'paper', 'scissors']
    
    while True:
        user_choice = input("\nEnter rock, paper, or scissors (or 'quit' to stop): ").lower()
        
        if user_choice == 'quit':
            print("\nThanks for playing!")
            print(f"Final Score - You: {user_score} | Computer: {comp_score}")
            break
            
        if user_choice not in options:
            print("Invalid choice. Please type rock, paper, or scissors.")
            continue
            
        comp_choice = random.choice(options)
        
        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {comp_choice}")
        
        if user_choice == comp_choice:
            print("It's a tie!")
        elif (user_choice == 'rock' and comp_choice == 'scissors') or \
             (user_choice == 'scissors' and comp_choice == 'paper') or \
             (user_choice == 'paper' and comp_choice == 'rock'):
            print("You win this round!")
            user_score += 1
        else:
            print("You lose this round!")
            comp_score += 1
            
        print(f"Score - You: {user_score} | Computer: {comp_score}")

if __name__ == "__main__":
    main()
