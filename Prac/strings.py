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