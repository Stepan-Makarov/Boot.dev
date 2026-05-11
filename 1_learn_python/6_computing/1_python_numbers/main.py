def calculate_damage(sword, arrow, spear, dagger, fireball):
    total_damage = sword + arrow + spear + dagger + fireball
    average_damage = total_damage / calculate_damage.__code__.co_argcount
    return total_damage, average_damage