def count_words(text):
    text = text.split()

    return len(text)

def count_characters(text):
    result = {}

    for character in text:
        if character.lower() in result:
            result[character.lower()] += 1
        else:
            result[character.lower()] = 1

    return result

def dict_to_dicts(dict):
    result = []

    for item in dict:
        result.append({"char": item, "num": dict[item]})

    return result

def sort_on(items):
    return items["num"]

def sort_dict(dict):
     dicts = dict_to_dicts(dict)
     dicts.sort(reverse=True, key=sort_on)

     return dicts
     
