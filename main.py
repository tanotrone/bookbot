from stats import word_count
from stats import char_count
from stats import sortdict
import sys

def get_book_text(path):
    with open(path) as f:
        return f.read()

    
def main ():
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    numbe = word_count(text)
    charnums = char_count(text) 
    sorteddict = sortdict(charnums)
    print_report(book_path, numbe, sorteddict)
    
    return text

def print_report(book_path, numbe, sorteddict):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {numbe} total words")
    print("--------- Character Count -------")
    for item in sorteddict:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")



if __name__ == "__main__":
    if len(sys.argv) == 2: 
        main()
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    