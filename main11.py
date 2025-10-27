class stringrev:
    def __init__(self):
        pass
    def reverse_word(self):
        sentence = input("Enter a word")
        words = sentence.split()
        revword = words[::-1]
        rev_sentence =" ".join(revword)
        return rev_sentence
rever = stringrev()
reversed_sentence = rever.reverse_word()
print("Reversed sentece", reversed_sentence)