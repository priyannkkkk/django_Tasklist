import secrets
import string

def generate_shadow_sentence(sentence: str):
    words = sentence.split()
    shadow_words = []

    for word in words:
        length = len(word)
        
        # more secure + fast random string
        new_word = ''.join(secrets.choice(string.ascii_lowercase) 
                           for _ in range(length))

        shadow_words.append(new_word)

    return " ".join(shadow_words)
