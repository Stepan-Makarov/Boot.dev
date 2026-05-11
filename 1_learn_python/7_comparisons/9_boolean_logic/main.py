def does_attack_hit(attack_roll, armor_class):
    return ((attack_roll !=1) & (attack_roll >= armor_class)) | (attack_roll == 20)
    
