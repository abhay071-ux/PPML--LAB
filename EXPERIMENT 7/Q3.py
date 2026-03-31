
paragraph = input("Enter a paragraph: ")

words = paragraph.split()

total_words = len(words)


palindrome_count = 0
for word in words:
    
    clean_word = ''.join(filter(str.isalnum, word)).lower()
    if clean_word == clean_word[::-1] and clean_word != "":
        palindrome_count += 1


print(f"\nTotal number of words: {total_words}")
print(f"Number of palindrome words: {palindrome_count}")


print("\nEach word reversed:")
for word in words:
    print(word[::-1], end=" ")
