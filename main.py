## Procedurally Generated Crossword Puzzle ##
import random

library = ["apple", "cheese", "pineapple", "program", "cantaloupe", "flowerpot", "table", "computer", "beige", "intelligence", "code", "unlimited"]
words = {}

rows, cols = 32, 32
grid = [[0 for _ in range(cols)] for _ in range(rows)]

first_word = True


def random_word():
    return random.choice(library)


def random_letter(word):
    return random.choice(word)


def write_word(word, direction, index, x=0, y=0):
    counter = 0
    coordinates = ()

    for char in word:
        grid[y][x] = char

        if direction == 1:
            x += 1
        elif direction == -1:
            y += 1

        if counter - 1 == index:
            coordinates = (y, x)
            print(f"coordinates: {coordinates}")

        counter += 1

    return coordinates


def pick_words():

    # initial random word.
    last_word = random_word()
    first_letter = random_letter(last_word)
    cross_index = last_word.index(first_letter)

    words[last_word] = cross_index
    library.remove(last_word)


    # pick next word based on random letter from last.
    picking = True
    while picking:

        # picks a new word and letter.
        new_word = random_word()
        new_letter = random_letter(new_word)

        if new_letter in last_word:
            cross_index = new_word.index(new_letter)
            print(f"Found {new_letter} in {new_word} at index {cross_index}")

            words[new_word] = cross_index
            library.remove(new_word)

            last_word = new_word
        else:
            continue

        if len(words) >= 6:
            picking = False

    return words


def create_crosswords():
    # for each word:

    # 1. pick a starting point
    # 2. place letter-by-letter from that point
    # 3. next words' starting point is found by checking if the word being placed matches the index, subtracting
    # that from either x or y; depending on the direction we're facing.

    current_direction = 1
    words_list = list(words.keys())

    # place first word in starting direction; ->
    current_word = next(iter(words))
    cross_index = words[current_word]
    next_coords = write_word(current_word, current_direction, cross_index)

    words.pop(current_word)
    words_list.remove(current_word)


    for word in words_list:
        x, y = next_coords

        cross_index = words[word] # value/index of crossword.
        next_coords = write_word(word, current_direction, cross_index, x, y)


        current_direction = -current_direction


print(pick_words(), "\n")

create_crosswords()

for row in grid:
    print(row)

# While adding the last word, make note of the random letter's index. For the new word, get the noted position of the last, the index of the new, and subtract
# the characters before the matching letter.