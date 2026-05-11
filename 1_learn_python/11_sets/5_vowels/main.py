def count_vowels(text):
    all_vowels = {
        "a", "e", "i", "o", "u",
        "A", "E", "I", "O", "U"
        }
    counter = 0
    unique_vowels = set()

    for char in text:
        if char in all_vowels:
            counter += 1
            if char not in unique_vowels:
                unique_vowels.add(char)
    return counter, unique_vowels
    
