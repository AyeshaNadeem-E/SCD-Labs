def parse_markdown_headers(text):
    """
    Convert markdown headers to ASCII formatting using character-level parsing.
    """
    result = []
    i = 0
    text_length = len(text)
    while i < text_length:
        if text[i] == '#':
            hash_count = 0
            while i + hash_count < text_length and text[i + hash_count] == '#':
                hash_count += 1
            if hash_count == 1 or hash_count == 2:
                if i + hash_count < text_length and text[i + hash_count] == ' ':
                    i = i + hash_count + 1
                    header_text = []
                    while i < text_length and text[i] != '\n':
                        header_text.append(text[i])
                        i += 1
                    header = ''.join(header_text)
                    if hash_count == 1:
                        result.append(header.upper())
                        result.append('\n')
                        j = 0
                        while j < len(header):
                            result.append('=')
                            j += 1
                    else:
                        result.append(header)
                        result.append('\n')
                        j = 0
                        while j < len(header):
                            result.append('-')
                            j += 1
                    continue
        result.append(text[i])
        i += 1
    return ''.join(result)


test1 = "# Main Title\nContent here\n## Subsection"
test2 = "Text before\n# Header in middle\nText after"
test3 = "### This should remain unchanged"
test4 = "#### Also unchanged\n# But this gets formatted"

print("Test 1 Output:")
print(parse_markdown_headers(test1))
print("\n----------------")
print("Test 2 Output:")
print(parse_markdown_headers(test2))
print("\n----------------")
print("Test 3 Output:")
print(parse_markdown_headers(test3))
print("\n----------------")
print("Test 4 Output:")
print(parse_markdown_headers(test4))
