from stats import get_num_words, get_num_chars, make_list
import sys


print(sys.argv)
print("Usage: python3 main.py <path_to_book>")


print("============ BOOKBOT ============")
print(f"Analyzing book found at {sys.argv[1]}...")
print("----------- Word Count ----------")
get_num_words()
print("--------- Character Count -------")
make_list(get_num_chars())
