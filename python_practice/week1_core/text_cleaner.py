import re


URL_PATTERN = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
EMOJI_PATTERN = re.compile(
    "[\U0001F1E6-\U0001F1FF"
    "\U0001F300-\U0001FAFF"
    "\u2600-\u27BF"
    "\uFE0F\u200D"
    "\U0001F3FB-\U0001F3FF"
    "\u20E3]"
)


def text_cleaner(text):
    """
    Removes URLs and emojis, normalizes whitespace, and lowercases text.

    Args:
        text (str): The input text to be cleaned.

    Returns:
        str: The cleaned text.
        
    """
    text = URL_PATTERN.sub("", text)
    text = EMOJI_PATTERN.sub("", text)
    text = re.sub(r"\s+", " ", text)
    return print(text.strip().lower())



text_cleaner("Check this out 😀 https://example.com   NOW!")
# -> "check this out now!"