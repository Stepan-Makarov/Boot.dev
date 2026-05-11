def merge(dict1, dict2):
    output_dict = {}
    for key in dict1:
        output_dict[key] = dict1[key]    
    for key in dict2:
        output_dict[key] = dict2[key]
    return output_dict