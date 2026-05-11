def calculate_experience_points(level):
    exp = 0
    for i in range (0, level):
        exp_for_level = i * 5
        exp = exp + exp_for_level
    return exp