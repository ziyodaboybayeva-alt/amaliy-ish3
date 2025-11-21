def reverse_words(text):
    words = text.strip().split()
    words.reverse()
    return " ".join(words)


print(reverse_words(" ooooooo 01 10"))        
print(reverse_words("  hello world!  "))       
print(reverse_words("07 75"))       
