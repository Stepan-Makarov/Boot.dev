def get_champion_slices(champions):
    list1 = champions[2:]
    list2 = champions[:-1]
    list3 = champions[::2]
    return list1, list2, list3
