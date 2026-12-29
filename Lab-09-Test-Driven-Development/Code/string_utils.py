def reverse_string(s):
    result = ""

    for letter in s:
        result = letter + result

    return result


def is_palindrome(s):
    text = s.lower().replace(" ", "")

    return text == reverse_string(text)


def count_vowels(s):
    count = 0

    for letter in s.lower():
        if letter in "aeiou":
            count += 1

    return count
