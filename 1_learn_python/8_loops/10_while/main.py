def regenerate(current_health, max_health, enemy_distance):
    while (current_health < max_health) & (enemy_distance > 3):
        current_health += 1
        enemy_distance -=2
    return current_health



"""In Fantasy Quest, player characters regenerate 
health when standing still while away from enemies. 
This means they will gain health but can't run 
from enemies that are coming towards them while 
regenerating.

Complete the regenerate function using a while 
loop. It takes current_health, max_health and 
enemy_distance integers and returns an integer.
"""