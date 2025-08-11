
def count_characters(text):
    map = {}
    for c in text:
        if c == " ":
            continue
        w = c.lower()
        if w in map:
            map[w] += 1
        else:
            map[w] = 1
    return map

def get_num_words(text):
    return len(text.split())

def sorted_map(map):
    return sorted(map.items(), key=lambda x: x[1], reverse=True)
