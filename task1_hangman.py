#!/usr/bin/env python3
"""Simple text-based Hangman game (5-word list)."""
import random

WORDS = ['python', 'planet', 'garden', 'wizard', 'mother']
MAX_WRONG = 6


def play():
    secret = random.choice(WORDS)
    guessed = set()
    wrong = 0
    print('Welcome to Hangman! Guess the word one letter at a time.')

    while True:
        display = ''.join(ch if ch in guessed else '_' for ch in secret)
        print('\nWord: ', ' '.join(display))
        print(f'Wrong guesses: {wrong}/{MAX_WRONG}  Used: {",".join(sorted(guessed))}')

        if '_' not in display:
            print('Congratulations — you guessed the word:', secret)
            break
        if wrong >= MAX_WRONG:
            print('Game over — you ran out of guesses. The word was:', secret)
            break

        guess = input('Enter a letter: ').strip().lower()
        if not guess or len(guess) != 1 or not guess.isalpha():
            print('Please enter a single letter (a-z).')
            continue
        if guess in guessed:
            print('You already tried', guess)
            continue

        guessed.add(guess)
        if guess not in secret:
            wrong += 1


if __name__ == '__main__':
    play()
