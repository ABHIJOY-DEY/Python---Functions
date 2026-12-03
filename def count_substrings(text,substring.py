def count_substrings(text,substring):
    count = text.count(substring)
    return count

text = input().strip()
substring = input().strip()


result = count_substrings(text, substring)
print(f"The substring '{substring}' appears {result} times in the text.")