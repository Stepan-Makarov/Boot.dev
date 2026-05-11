def take_magic_damage(health, resist, amp, spell_power):
    damage = spell_power * amp
    real_damage = damage - resist
    new_health = health - real_damage
    return new_health

#health: The player's starting health
#resist: The player's magic resistance. This reduces the damage they take by a static amount
#amp: The attacker's magic amplification. This increases the damage they deal by a multiplier
#spell_power: The base damage of the spell