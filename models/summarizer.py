import nltk
from nltk.tokenize import sent_tokenize

# download required resources
nltk.download('punkt')
nltk.download('punkt_tab')

def generate_summary(text):

    sentences = sent_tokenize(text)

    if len(sentences) <= 2:
        return text

    summary = " ".join(sentences[:2])
    return summary
