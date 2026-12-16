## Procedurally Generated Crossword Puzzle ##
import random

library = ["apple", "cheese", "pineapple", "program", "cantaloupe", "flowerpot", "table", "computer", "beige", "intelligence", "code", "unlimited"]

grid = {}
words = []


def random_word():
    return random.choice(library)


def pick_words():

    # initial random word.
    last_word = random.choice(library)
    words.append(last_word)
    library.remove(last_word)

    # pick next words based on random letters from last.
    picking = True
    while picking:
        new_word = random_word()

        new_letter = random.choice(new_word)
        if new_letter in last_word:
            print(f"Found {new_letter} in {new_word}")

            words.append(new_word)
            library.remove(new_word)

            last_word = new_word
        else:
            continue

        if len(words) == 6:
            picking = False

    return words


print(pick_words())
