from textblob import TextBlob

def check_grammar(text):
    blob = TextBlob(text)
    return blob.correct()