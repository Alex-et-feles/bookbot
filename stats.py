import sys


def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()


def get_num_words():
    text_as_string = str(get_book_text(sys.argv[1]))
    text_list = text_as_string.split()
    num_words = len(text_list)
    print(f"Found {num_words} total words")


def get_num_chars():
    alpha_string = ""
    char_dict = {}
    block_string = str(get_book_text(sys.argv[1]))
    text_as_string = list(block_string)
    for char in text_as_string:
        if char.isalpha() is True:
            alpha_string += char
        else:
            continue
    lowered = alpha_string.lower()
    for char in lowered:
        if char not in char_dict:
            char_dict[char] = 1
        else:
            char_dict[char] += 1
    return char_dict


# this makes a dictionary (dict) into a list of smaller key-value dictionaries, i.e.: [{"key":value}, {"key":value}] etc. and then sorts it by the value of each key
# from largest to smallest.
def make_list(dict):
    dict_list = []
    for pair in dict:
        dict_list.append({pair: dict[pair]})
    dict_list.sort(
        reverse=True, key=lambda d: list(d.values())[0]
    )  # the lambda part sorts by the value!
    for d in dict_list:
        for key, value in d.items():
            print(f"{key}: {value}")
