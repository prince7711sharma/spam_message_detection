import re

def extract_urls(text):

    pattern = r"(https?://\S+|www\.\S+)"

    return re.findall(pattern, text)