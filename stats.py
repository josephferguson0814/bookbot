#Accepts a string as an argument and returns the length of the string
def num_words(text):
    return len(text.split())

#Accepts a string and returns a dictionary where the keys are the characters and the values are their frequency
def num_unique_characters(text):
    char_dict = {}
    for char in text:
        if char.isalpha():
            char = char.lower()
            if char in char_dict:
                char_dict[char] += 1
            else:
                char_dict[char] = 1
    return char_dict

#Helper function for sort method
def sort_on(items):
    return items["num"]

#Turns the dictionary we got from num_unique_characters into a list of dictionaries where each dictionary is formatted like this: {"char": e, "num": 10000}
def dict_to_list_of_dicts(dict):
    unsorted_list = []
    for item in dict:
        current_dict = {}
        current_dict["char"] = item
        current_dict["num"] = dict[item]
        unsorted_list.append(current_dict)
    
    return unsorted_list

#Turns the unsorted list of dictionaries into a list of dictionaries sorted by character frequency
def sorted_list(list_of_dicts):
    list_of_dicts.sort(reverse=True, key=sort_on)
    return list_of_dicts

