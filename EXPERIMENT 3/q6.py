value=input("Enter an alphabet to check wheather it is a vowel or not: ")
alph=value.lower()

if(alph=='a'):
    print("It is a vowel")
elif(alph=='e'):
    print("It is a vowel")
elif(alph=='i'):
    print("It is a vowel")
elif(alph=='o'):
    print("It is a vowel")
elif(alph=='u'):
    print("It is a vowel")
else:
    print("It is not a vowel")

""" Another Method """

value = input("Enter an alphabet: ")
alph = value.lower()

if alph in 'aeiou':
    print("It is a vowel")
else:
    print("It is a consonant")

    