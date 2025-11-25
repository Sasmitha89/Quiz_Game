import random

lives = 9
words = ['pizza','fairy','teeth','shirt','otter','plane']
hints = {
    'pizza': 'A popular Italian food with cheese and toppings',
    'fairy': 'A magical creature with wings from folklore',
    'teeth': 'You use these to chew food in your mouth',
    'shirt': 'A piece of clothing for your upper body',
    'otter': 'A playful aquatic mammal that loves water',
    'plane': 'A vehicle that flies in the sky'
}
secret_word = random.choice(words)
clue = list('?????')
heart_symbol = u'\u2764'
guessed_word_correctly = False
hint_used = False

def update_clue(guessed_letter, secret_word, clue):
    index = 0
    while index < len(secret_word):
        if guessed_letter == secret_word[index]:
            clue[index] = guessed_letter
        index = index + 1

print("Welcome to the Word Guessing Game!")
print(f"The word has {len(secret_word)} letters.")

while lives > 0:
    print('\nCurrent clue:', ' '.join(clue))
    print('Lives left: ' + heart_symbol * lives)
    
    if not hint_used and lives <= 3:
        print("Type 'hint' for a clue!")
    
    guess = input('Guess a letter or the whole word: ').lower()
    
    if guess == 'hint' and not hint_used:
        print(f" Hint: {hints[secret_word]}")
        hint_used = True
        continue
    elif guess == 'hint' and hint_used:
        print("You already used your hint!")
        continue
    
    if guess == secret_word:
        guessed_word_correctly = True
        break

    if len(guess) == 1 and guess in secret_word:
        print("Correct guess!")
        update_clue(guess, secret_word, clue)

        # Check if word is complete
        if '?' not in clue:
            guessed_word_correctly = True
            break
    else:
        print('Incorrect, You lose a life')
        lives = lives - 1

if guessed_word_correctly:
    print('\n You won! The secret word was ' + secret_word)
else:
    print('\n You lost! The secret word was ' + secret_word)