# Word frequency counter. 
# Read a text file, lowercase it, strip punctuation,and return the 10 most common words, 
# write it once with a plain dict and once collections.counter.

article = """The quick brown fox jumps over the lazy dog. The dog, tired of the fox, barked at the moon; but the moon did not answer. "Why does the fox always run?" the dog asked. The fox laughed and said, "Because the world is wide, and a fox is quick!"

So the dog got up, shook off the dust, and followed the fox down the road. The road was long, and the night was cold, but the dog did not stop. A good dog never stops. The fox, who was quick but not unkind, slowed down so the dog could catch up.

By morning, the fox and the dog were friends. The moon went to sleep, the sun came up, and the road, once long and cold, was warm and bright. And that, they say, is how the fox and the dog became the best of friends."""

read = open("article.txt", "w") #create a new file called article.txt and write the article to it
read.write(article) # write the article to the file
read.close() # close the file

with open("article.txt", "r") as file: #read the file and store the content in a variable called content
    content = file.read()

word_counter = content.lower().strip() #strip the content of the file and convert it to lowercase
word_counter = word_counter.replace(".", "") #strip the content of the file of punctuation '.'
word_counter = word_counter.replace(",", "") #strip the content of the file of punctuation ','

# .split() splits the string by whitespace into a list of words
wordList = word_counter.split() # split the string into a list of words
counter_dict = {} # create a dictionary to store the word frequency count
for word in wordList: # iterate through the list of words and update the dictionary with the word frequency count
    counter_dict[word] = counter_dict.get(word, 0) + 1

print(counter_dict)

sorted_dict = sorted(counter_dict.items(), key=lambda x: x[1], reverse=True) # sort the dictionary by value in descending order
print(sorted_dict[:10]) # print the 10 most common words
for word, count in sorted_dict[:10]: # iterate through the 10 most common words and print them
    print(f"{word}: {count}")
    
from collections import Counter

counter_obj = Counter(wordList)
top_10_counter = counter_obj.most_common(10)

print("\n--- Top 10 words using collections.Counter ---")
for word, count in top_10_counter:
    print(f"{word}: {count}")    

# in creating a word frequency counter, from a list of words, 
# the first step is read the file and store the content in a variable called content. 
# The next step is to lowercase the content of the file and strip it of punctuation. 
# The next step is to split the string by whitespace into a list of words. 
# The next step is to create a dictionary to store the word frequency count. 
# The next step is to iterate through the list of words and update the dictionary with the word frequency count. 
# Finally, print the dictionary with the word frequency count.