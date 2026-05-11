def get_most_common_enemy(enemies_dict):
    max_value = float("-inf")
    enemy_with_max_value = None
    for name in enemies_dict:
        count = enemies_dict[name]
        if count > max_value:
            max_value = count
            enemy_with_max_value = name
    return enemy_with_max_value