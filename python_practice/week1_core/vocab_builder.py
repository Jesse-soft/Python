import re
def encode(text):
    
    words = re.findall(r"\b\w+'?\w*\b", text)
    words = [word.lower() for word in words]
    new_vocab = sorted(list(set(words)))
    vocab_dict = {i:word  for i, word in enumerate(new_vocab, start=1)}
    return vocab_dict

with open("article.txt", "r") as file:
    content = file.read()



def decode(vocab_dict, indices):
    decoded_words = [vocab_dict[i] for i in indices if i in vocab_dict]
    return " ".join(decoded_words)

print(decode(encode(content), range(0, 10)))