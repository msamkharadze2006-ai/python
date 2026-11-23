"""
Python 2026 Assignment 01
"""

# IMPORTANT: assign the parts of your name and your student ID to these variables!
first_name = "Mikheil"
family_name = "Samkharadze"
student_id = "7776089"


def br_to_am(word):
    """
    Transform a word with "ou" (like "colour" in British English)
    by guessing its American English variant with "o" instead ("color").
    """
    if "ou" in word:
        word = word.replace("ou", "o")

    return word


def pig_latin(word):
    """
    Transform a word to its Pig Latin variant. In Pig Latin,
    the first letter is moved to the end of the word and a
    suffix "ay" added after it.
    """
    piglatin = word[1:] + word[0] + "ay"
    return piglatin


def pig_latin_name(name):
    """
    Transform a name to the Pig Latin variant (paying attention to capital letters).
    """
    piglatin_advanced = name[1].upper() + name[2:] + name[0].lower() + "ay"
    return piglatin_advanced


# paste your test code here (will not be tested)
if __name__ == '__main__':
# little comment here, you can write any name inside the piglating program and 
# can write any word in br_to_am program 
# i just wanted to make clear you can also use input, but input needs manual set up
# so i just left it out this should be easier to automate
    print(br_to_am("colour"))
    print(pig_latin_name("Mikheil"))
    print(pig_latin("Mikheil"))
