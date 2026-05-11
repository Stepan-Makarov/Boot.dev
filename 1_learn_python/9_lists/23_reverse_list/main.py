def reverse_list(items):
    reverse_items = []
    for i in range(0, len(items)):
        item = items.pop()
        reverse_items.append(item)
    return reverse_items


    """ 
    тоже работает
    reverse_items = []
    for i in range(len(items)-1, 0-1, -1):
        item = items[i]
        reverse_items.append(item)
    return reverse_items 
    """