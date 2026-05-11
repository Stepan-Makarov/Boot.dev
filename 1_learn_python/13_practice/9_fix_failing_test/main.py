def avg_luck_boost(luck_boosts):
    total = 0
    if len(luck_boosts) == 0:
        return float(total)
    for boost in luck_boosts:
        total += boost
    return total / len(luck_boosts)
