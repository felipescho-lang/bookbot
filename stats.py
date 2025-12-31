def count_words(file):
    return len(file.split())

def count_characters(file):
    characters = {}
    for char in file:
        lowered = char.lower()
        if lowered in characters:
            characters[lowered] += 1
        else:
            characters[lowered] = 1
    return characters

def sorted_dictionary(file):
    dictionary_list = []
    counts = count_characters(file)
    for char in counts:
        characters_dict = {}
        characters_dict["char"] = char
        characters_dict["num"] = counts[char]
        dictionary_list.append(characters_dict)

    def sort_on(items):
        return items["num"]
    
    dictionary_list.sort(reverse=True, key=sort_on)
    return dictionary_list