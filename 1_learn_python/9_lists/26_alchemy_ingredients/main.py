def check_ingredient_match(recipe, inventory):
    have_items = []
    needed_items = []
    output_percentage = 100.
    for item in recipe:
        if item in inventory:
            have_items.append(item)
        else:
            needed_items.append(item)
    if len(needed_items) > 0:
        have_not_percentage = (len(needed_items) * 100)/(len(recipe))
        output_percentage = 100 - have_not_percentage
        return output_percentage, needed_items
    
    return output_percentage, needed_items

