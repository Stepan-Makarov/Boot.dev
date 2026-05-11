def count_words(string_text):
    num_words = string_text.split()
    return len(num_words)


# return {'p': 6121, 'r': 20818, 'o': 25225, ...}
def count_chars(string_text):
    text_to_lower = string_text.lower()
    output_dict = {}
    for char in text_to_lower:
        if char in output_dict:
            output_dict[char] += 1
        else:
            output_dict[char] = 1
    return output_dict


# return [{'char': 'e', 'num': 44538}, {'char': 't', 'num': 29493}, ...]
def sort_dict(dictionary):
    list_of_dicts = []
    for item in dictionary:
        if item.isalpha():
            new_dict = {"char": item, "num": dictionary[item]}
            list_of_dicts.append(new_dict)
    list_of_dicts.sort(reverse=True, key=sort_on)
    return list_of_dicts


def sort_on(list_of_dict):
    return list_of_dict["num"]
