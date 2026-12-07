"""
Python 2026 Assignment 03
"""

# IMPORTANT: assign the parts of your name and your student ID to these variables!
first_name = "Mikheil"
family_name = "Samkharadze"
student_id = "7776089"

auxiliaries = ["be", "am", "are", "is", "was", "were", "being", "been", "can", "cannot", "could", "dare", "dares",
               "dared", "do", "does", "did", "have", "has", "had", "having", "may", "might", "must", "need", "needs",
               "needed", "ought", "shall", "should", "will", "won't", "would"]

determiners = ["the", "a", "an", "this", "that", "these", "those", "my", "your", "his", "her", "its", "our", "few",
               "little", "much", "many", "most", "some", "any", "enough", "all", "both", "half", "either", "neither",
               "each", "every", "other", "another", "such", "what", "rather", "quite"]

prepositions = ["aboard", "about", "above", "absent", "across", "cross", "after", "against", "along", "alongside",
                "amid", "among", "apropos", "around", "round", "as", "astride", "at", "atop", "bar", "before",
                "behind", "below", "beneath", "beside", "beneath", "beside", "besides", "between", "beyond", "but",
                "by", "circa", "despite", "spite", "down", "during", "except", "for", "from", "in", "inside", "into",
                "less", "like", "minus", "near", "nearer", "nearest", "notwithstanding", "of", "off", "on", "onto",
                "opposite", "out", "outside", "over", "pace", "past", "per", "plus", "post", "pre", "pro", "qua", "re",
                "sans", "save", "short", "than", "through", "throughout", "till", "to", "toward", "towards", "under",
                "underneath", "unlike", "until", "unto", "up", "upside", "versus", "via", "vice", "vis-à-vis", "with",
                "within", "without", "worth"]

pronouns = ["i", "you", "he", "she", "it", "we", "they"]


def tokenize_space(sentence):
    """
    Tokenizes a sentence using empty spaces as a delimiter.
    """
    return sentence.split()


def tokenize_smart(sentence):
    """
    Tokenizes a sentence into tokens (words, punctuation).
    """
    tokens = []
    punctuation = [".", ",", "!", "?", ";", ":"]

    for word in sentence.split():
        trailing = []
        while len(word) > 1 and word[-1] in punctuation:
            trailing.append(word[-1])
            word = word[:-1]
        tokens.append(word)
        for mark in reversed(trailing):
            tokens.append(mark)

    return tokens


def print_tokens(sentence):
    """
    Splits the sentence into tokens and prints them.
    """
    for token in tokenize_smart(sentence):
        print(token)


def is_auxiliary(token):
    """
    Checks whether a token is an auxiliary.
    """
    return token.lower() in auxiliaries


def is_determiner(token):
    """
    Checks whether a token is a determiner.
    """
    return token.lower() in determiners


def is_preposition(token):
    """
    Checks whether a token is a preposition.
    """
    return token.lower() in prepositions


def is_subject_pronoun(token):
    """
    Checks whether a token is a subject pronoun.
    """
    return token.lower() in pronouns


def normalize(token):
    """
    Normalizes the token by transforming it to lower case and removing the negation "n't".
    """
    token = token.lower()
    if token[-3:] == "n't":
        return token[:-3]
    return token


def detect_pos(sentence):
    """
    Determines the part-of-speech of the word 'force' in the sentence.
    """
    tokens = []
    for token in tokenize_smart(sentence):
        tokens.append(normalize(token))

    if "force" not in tokens:
        return "Unknown"

    i = tokens.index("force")

    if i > 0:
        prev_tok = tokens[i - 1]
        if is_determiner(prev_tok) or is_preposition(prev_tok):
            return "NOUN"
        if is_subject_pronoun(prev_tok) or is_auxiliary(prev_tok):
            return "VERB"

    if i < len(tokens) - 1:
        next_tok = tokens[i + 1]
        if is_determiner(next_tok):
            return "VERB"

    return "Unknown"


if __name__ == '__main__':
    print(detect_pos("Don't force the child to eat."))
    print(detect_pos("They used force."))