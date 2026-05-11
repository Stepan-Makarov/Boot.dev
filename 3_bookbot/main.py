import sys

from stats import count_chars, count_words, sort_dict


def get_book_text(file_path):
    with open(file_path, encoding="UTF-8") as f:
        file_content = f.read()
        return file_content


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    num_words = count_words(book_text)

    # {'p': 6121, 'r': 20818, 'o': 25225, ...}
    chars_dict = count_chars(book_text)

    # [{'char': 'e', 'num': 44538}, {'char': 't', 'num': 29493}, ...]
    sorted_dict = sort_dict(chars_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_dict:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
    print(sys.argv)


main()


# r"books/frankenstein.txt"
