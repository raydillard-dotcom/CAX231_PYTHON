
def mysplit(strng):
    result = []
    word = ""

    for ch in strng:
        if ch.isspace():
            if word:
                result.append(word)
                word = ""
        else:
            word += ch

    if word:
        result.append(word)

    return result


print(mysplit("To be or not to be, that is the question"))
print(mysplit("To be or not to be,that is the question"))
print(mysplit("   "))
print(mysplit(" abc "))
print(mysplit(""))