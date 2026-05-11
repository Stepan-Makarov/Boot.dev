def combat_evaluation(player_power, enemy_defense):
    advantage, disadvantage, evenly_matched = False, False, False

    if player_power > enemy_defense:
        advantage, disadvantage, evenly_matched = True, False, False

    elif player_power == enemy_defense:
        advantage, disadvantage, evenly_matched = False, False, True
    else:
        advantage, disadvantage, evenly_matched = False, True, False

    return advantage, disadvantage, evenly_matched


#python 13_combat_advantage/test_main.py 