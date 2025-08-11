import sys
from stats import get_num_words, count_characters, sorted_map

def get_boot_text(path):
    with open(path) as f:
        return f.read()


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_content = get_boot_text(sys.argv[1])
    sorted_characters = sorted_map(count_characters(file_content))

    print("============ BOOKBOT =============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(file_content)} total words")
    print("--------- Character Count -------")
    for c in sorted_characters:
        if c[0].isalpha():
            print(f"{c[0]}: {c[1]}")
    print("============= END ===============")

if __name__ == "__main__":
    main()
