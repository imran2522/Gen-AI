"""Practice string indexing, slicing, methods, loops, and f-strings."""

# 1. Full name formatter
first_name = input("First name: ").strip()
last_name = input("Last name: ").strip()
print(f"Full Name: {first_name.title()} {last_name.title()}")

# 2. Character count
sentence = input("Enter a sentence: ")
print(f"Total: {len(sentence)}, Without spaces: {len(sentence.replace(' ', ''))}")

# 3. Slicing practice
text = "Saylani Mass IT Training"
print(f"First 7 characters: {text[:7]}")
print(f"Last 8 characters: {text[-8:]}")
print(f"Reversed: {text[::-1]}")

# 4. Vowel counter
word = input("Enter a word: ")
vowel_count = 0
for character in word:
    if character.lower() in "aeiou":
        vowel_count += 1
print(f"Vowels: {vowel_count}")

# 5. Palindrome check
word = input("Enter a word: ")
left = 0
right = len(word) - 1
is_palindrome = True

while left < right:
    if word[left].lower() != word[right].lower():
        is_palindrome = False
        break
    left += 1
    right -= 1

if is_palindrome:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")

# 6. Word counter
sentence = input("Enter a sentence: ")
word_count = 0
current_word = ""
longest_word = ""

for character in sentence:
    if character.isspace():
        if current_word:
            word_count += 1
            if len(current_word) > len(longest_word):
                longest_word = current_word
            current_word = ""
    else:
        current_word += character

if current_word:
    word_count += 1
    if len(current_word) > len(longest_word):
        longest_word = current_word

print(f"Words: {word_count}, Longest: {longest_word}")

# 7. Replace and clean
msg = " I love Java. Java is great! "
cleaned_msg = msg.strip().replace("Java", "Python")
print(cleaned_msg)

# 8. Email username
email = input("Enter an email address: ")
at_position = email.find("@")
username = email[:at_position]
domain = email[at_position + 1:]
print(f"Username: {username}, Domain: {domain}")

# 9. Password strength
password = input("Enter a password: ")
has_uppercase = False
has_lowercase = False
has_digit = False
for character in password:
    if character.isupper():
        has_uppercase = True
    elif character.islower():
        has_lowercase = True
    elif character.isdigit():
        has_digit = True

if len(password) < 8:
    print("Weak: fewer than 8 characters")
elif not has_uppercase:
    print("Weak: no uppercase letter")
elif not has_lowercase:
    print("Weak: no lowercase letter")
elif not has_digit:
    print("Weak: no digit")
else:
    print("Strong")

# 10. Character frequency
word = input("Enter a word: ")
seen_characters = ""
frequency_output = ""

for character in word:
    if character not in seen_characters:
        count = 0
        for other_character in word:
            if other_character == character:
                count += 1

        if frequency_output:
            frequency_output += ", "
        frequency_output += f"{character}: {count}"
        seen_characters += character

print(frequency_output)     
