def key_value(sentence):
    result = {}
    for char in sentence:
        if char != ' ':
            result[char] = result.get(char, 0) + 1
    return result
sentence = input("Enter a sentence: ")
print(key_value(sentence))
