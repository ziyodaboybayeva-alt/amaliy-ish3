def vowels(word):
    vowel_set = "aeiou"
    count = 0
    for ch in word.lower():
        if ch in vowel_set:
            count += 1
    return count


def consonants(word):
    vowel_set = "aeiou"
    count = 0
    for ch in word.lower():
        if ch.isalpha() and ch not in vowel_set:
            count += 1
    return count


print(vowels('Jameel SAEB'))           
print(consonants('He|\\o mY Fr*end'))  
print(consonants("Smithsonian"))       
print(vowels("Smithsonian"))           
