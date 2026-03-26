import sys
from stats import count_words, count_characters, sort_dict

def get_book_text(path):
    content = ""
    
    with open(path) as f:
        content = f.read()

    return content

def print_report(path, word_count, character_count_dict):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for item in character_count_dict:
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")

    print("============= END ===============")

def main():
    path = ""

    if len(sys.argv) == 2:
        path = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    text = get_book_text(path)
    word_count = count_words(text)
    character_count = count_characters(text)
    sorted_character_count = sort_dict(character_count)

    print_report(path, word_count, sorted_character_count)


main()