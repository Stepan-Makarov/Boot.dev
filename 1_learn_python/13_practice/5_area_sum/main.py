def area_sum(rectangles):
    output = 0
    for rectangle in rectangles:
        area = rectangle["height"] * rectangle["width"]
        output += area
    return output
