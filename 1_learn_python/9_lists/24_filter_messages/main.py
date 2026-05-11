def filter_messages(messages):
    list_output = []
    count_list_output = []

    for message in messages:
        message_words = message.split()
        normal_words = []
        dang_words = []
        for word in message_words:
            if word == "dang":
                dang_words.append(word)
            else:
                normal_words.append(word)
        list_output.append(" ".join(normal_words))
        count_list_output.append(len(dang_words))
    return list_output, count_list_output
