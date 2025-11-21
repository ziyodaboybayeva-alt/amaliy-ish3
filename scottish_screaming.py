def to_scottish_screaming(text):
    vowels = "aeiouAEIOU"
    result = ""

    for ch in text:
        if ch in vowels:
            result += "E"
        else:
            result += ch

    return result.upper()



print(to_scottish_screaming("hello world"))  


print(to_scottish_screaming("oo qanday gozal bu olam"))  

print(to_scottish_screaming("fleshka bomi?"))

