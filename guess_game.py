import random

easy_words = [
    "cat", "dog", "book", "car", "fish",
    "ball", "tree", "milk", "apple", "sun"
]

medium_words = [
    "garden", "planet", "school", "friend", "animal",
    "travel", "river", "butterfly", "guitar", "silver"
]

hard_words = [
    "encyclopedia", "microscope", "astronomy", "psychology", "algorithm",
    "philosophy", "architecture", "laboratory", "university", "revolution"
]

print("*********** Welcome to the Guessing Game **********")

level = input("Choose difficulty level (easy/medium/hard): ").strip().lower()

if level == "easy":
    my_word = random.choice(easy_words)
elif level == "medium":
    my_word = random.choice(medium_words)
elif level == "hard":
    my_word = random.choice(hard_words)
else:
    print("Invalid level selected. Defaulting to easy level.")
    my_word = random.choice(easy_words)

print(f"\n Hint: The word has {len(my_word)} letters.")

try_count = 0
print(f"\nYou have chosen the {level} level. Try to guess the word!")

while True:
    guess = input("Enter your guess: ").strip().lower()
    try_count += 1

    if guess == my_word:
        print(f"Congratulations! You've guessed the word '{my_word}' in {try_count} tries.")
        break

    hint = ""

    for i in range(len(my_word)):
        if i < len(guess) and guess[i] == my_word[i]:
            hint += guess[i]
        else:
            hint += "_"

    print(f"Hint: {hint} (Try {try_count})")

print("Thank you for playing the Guessing Game! Goodbye!")

