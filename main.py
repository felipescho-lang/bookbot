import sys
from stats import count_words
from stats import count_characters
from stats import sorted_dictionary

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    bookpath = sys.argv[1]
    text = get_book_text(bookpath)
    num_words = count_words(text)
    print(f"Found {num_words} total words")
    #print(count_characters(text))
    for item in sorted_dictionary(text):
        char = item["char"]
        if not char.isalpha():
            continue
        print(f"{char}: {item['num']}")

if not len(sys.argv) == 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    main()
