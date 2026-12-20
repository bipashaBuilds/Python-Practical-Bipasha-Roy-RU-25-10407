# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 1
# Question Number: 1.2

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [part for part in paragraph.replace("!", ".").replace("?", ".").split(".") if part.strip()]

uppercase = sum(1 for ch in paragraph if ch.isupper())
lowercase = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(1 for ch in paragraph if not ch.isalnum() and not ch.isspace())

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = []
reversed_words = []

for word in words:
    clean_word = word.strip(".,!?;:()[]{}\"'").lower()
    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)
    reversed_words.append(word[::-1])

print("Palindrome words:", palindrome_words)
print("Reversed words:", reversed_words)

# Mask the middle part of an email-like word or phone number.
masked_preview = paragraph
for word in words:
    if "@" in word and "." in word:
        parts = word.split("@")
        if len(parts[0]) > 2:
            masked = parts[0][:2] + "*" * (len(parts[0]) - 2)
            masked_preview = masked_preview.replace(word, masked + "@" + parts[1])
    elif word.isdigit() and len(word) >= 7:
        masked_preview = masked_preview.replace(word, word[:2] + "*" * (len(word) - 4) + word[-2:])

print("Masked preview:", masked_preview)

checks = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    " " not in password
]

print("\n--- PASSWORD POLICY ---")
rule_names = [
    "At least 10 characters",
    "Contains uppercase and lowercase letters",
    "Contains a digit",
    "Contains a special symbol",
    "Does not contain spaces"
]

score = 0
for i in range(len(checks)):
    print(rule_names[i] + ":", "Passed" if checks[i] else "Failed")
    if checks[i]:
        score += 1

print("Password strength:", score, "/ 5")
