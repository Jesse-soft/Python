import re
# count the number of words in the text.
with open("article.txt", "r") as file:
    content = file.read()
    
words = re.findall(r"\b\w+'?\w*\b", content)

words = [word.lower() for word in words]
word_set = set(words)

print(f"Unique words: {len(word_set)}")
word_count = len(words)
print(f"Word count: {word_count}")
for word in word_set:
    print(f"{word}: {words.count(word)}")