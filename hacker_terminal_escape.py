import random

# Generate a random 3-digit code as a string
# Each digit will be between 0–9
secret_code = str(random.randint(100, 999))

# Number of attempts the player gets
max_attempts = 7

print("💻 WELCOME TO HACKER TERMINAL ESCAPE 💻")
print("Guess the 3-digit secret code.")
print("You have", max_attempts, "attempts.\n")

attempts = 0

while attempts < max_attempts:
    guess = input("Enter your guess: ")
    
    if not guess.isdigit() or len(guess) != 3:
        print("❌Invalid input. Please enter a 3-digit number.")
        continue
    
    
    if guess == secret_code:
        print("🚀 You win! The secret code was", secret_code)
        break
    
    for i in range(3):
        if guess[i] == secret_code[i]:
            print(f"Digit {i+1}: 🔥 Hot (correct position)")
        elif guess[i] in secret_code:
            print(f"Digit {i+1}: ❄️ Warm (wrong position)")
        else:
            print(f"Digit {i+1}: ❌ Cold")
    
    attempts += 1
    print("Attempts left:", max_attempts - attempts)
    print()
    
if guess != secret_code:
    print("💀 SYSTEM LOCKED.")
    print("The secret code was:", secret_code)