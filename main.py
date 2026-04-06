import random
import string
from visual import lives_visual_dict

from words import words

def get_a_valid_word(words):
    word = random.choice(words)
    while "-" in word or " " in word:
        word = random.choice(words)
    
    return word.upper()

def hangman():
    word = get_a_valid_word(words)
    word_letters = set(word)
    alphabet = set(string.ascii_uppercase)
    incorrect_letters = set()
    correct_letters = set()
    guessed_letters = set()
    
    lives = 7

    while len(word_letters) > 0 and lives > 0:
        print("\nIncorrect letters: ", ' '.join(incorrect_letters))
        print("Correct letters: ", ' '. join(correct_letters))

        word_list = [letter if letter in guessed_letters else '-' for letter in word]
        print(lives_visual_dict[lives])
        print('Current word: ', ' '.join(word_list))

        user_letter = input("Guess a letter: ").upper()
        if len(user_letter) != 1:
            print("Please enter a single letter: ")
            continue
        if user_letter in alphabet - guessed_letters:
            guessed_letters.add(user_letter)
            if user_letter in word_letters:
                word_letters.remove(user_letter)
                correct_letters.add(user_letter)
            
            else: 
                incorrect_letters.add(user_letter)
                lives -= 1
       
        elif user_letter in guessed_letters:
            print("You already guessed that letter, try again")
        
        else:
            print("Invalid letter, please try again")

    if lives > 0:
        print(f'You won!, you correctly guessed {word}')
    else: 
        print("Incorrect letters: ", ' '.join(incorrect_letters))
        print(lives_visual_dict[lives])
        print("You ran out of lives! :(")
        print(f"The correct word was {word}")

hangman()