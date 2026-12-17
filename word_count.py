def count_words(text):
    count = {}
    words = text.lower().split()
    for word in words:
        if word in count:
            count[word] += 1
        else:
            count[word] = 1
    return count              


print(count_words("to be or not to be"))