def join_strings(strings):
    output_string = ""
    for s in range(0, len(strings)):
        if s == len(strings) - 1:
            output_string += strings[s]
            return output_string
        output_string += strings[s] + ","
    return output_string
