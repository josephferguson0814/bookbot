from stats import num_words, num_unique_characters, dict_to_list_of_dicts, sorted_list

#Function that takes the file path and opens the text file
def get_book_text(file_path):
    file_output = ''
    with open(file_path, 'r') as f:
        file_output = f.read()
        return file_output
    
#The main function exits the program if the user didn't use the right arguments for the CLI command, then takes the text that the user specified and outupts a clean report to the console
def main():
    import sys

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = f"{sys.argv[1]}"
    text = get_book_text(book_path)
    num_words_var = num_words(text)
    chars_dict = num_unique_characters(text)
    list_of_dicts = dict_to_list_of_dicts(chars_dict)
    sorted_book = sorted_list(list_of_dicts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words_var} total words")
    print("--------- Character Count -------")
    for item in sorted_book:
        print(f"{item["char"]}: {item["num"]}")

    print("============= END ===============")
     

main()
