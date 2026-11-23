"""
Python 2026 Assignment 02
"""

# IMPORTANT: assign the parts of your name and your student ID to these variables!
first_name = "Mikheil"
family_name = "Samkharadze"
student_id = "7776089"


def is_vowel(letter):
    if len(letter) == 1 and letter in "EeÖöAaOoİiÜüIıUu":
        return True
    else:
        return False





def ends_in_vowel(word):
    if is_vowel(word[-1]):
        return True
    else:
        return False

def get_last_vowel(word):
    if word == "":
        return None
    if is_vowel(word[-1]):
        return word[-1]
    if len(word) >= 2 and is_vowel(word[-2]):
        return word[-2]
    if len(word) >= 3 and is_vowel(word[-3]):
        return word[-3]
    return None



def is_voiced(consonant):
    if consonant in "bBcCdDgğĞGjJlLmMnNrRvVyYzZ":
        return True
    else:
        return False


def i_type_harmony(vowel):
    if vowel in "ÖöÜü":
        return "ü"
    elif vowel in "OoUu":
        return "u"
    elif vowel in "Eeİi":
        return "i"
    elif vowel in "AaIı":
        return "ı"
    return None
        
   


def a_type_harmony(vowel):
    if vowel in "EeİiÖöÜü":
        return "e"
    elif vowel in "AaIıOoUu":
        return "a"
    return None


def consonant_harmony(noun):
    if  is_voiced(noun[-1]) or is_vowel(noun[-1]):
        return "d"
    else:
        return "t"



def inflect_noun(lemma, case, number):
    stem = lemma

    # 1. Plural suffix (-lar / -ler)
    if number == "plural":
        stem += "l" + a_type_harmony(get_last_vowel(stem)) + "r"

    # 2. Glide consonant 'y' if stem ends in a vowel and case is ACC, GEN, or DAT
    if ends_in_vowel(stem) and case in ("ACC", "GEN", "DAT"):
        stem += "y"

    # 3. Append case suffix
    v = get_last_vowel(stem)
    if case == "NOM":
        return stem
    elif case == "ACC":
        return stem + i_type_harmony(v)
    elif case == "DAT":
        return stem + a_type_harmony(v)
    elif case == "LOC":
        return stem + consonant_harmony(stem) + a_type_harmony(v)
    elif case == "ABL":
        return stem + consonant_harmony(stem) + a_type_harmony(v) + "n"
    elif case == "GEN":
        return stem + i_type_harmony(v) + "n"







def print_paradigm(lemma):
    """
    Bonus task: print the full singular and plural paradigm of a Turkish noun to the console.
    """
    pass


if __name__ == '__main__':
#   print(is_vowel("a"))   # True
# print(is_vowel("b")) 
# print (get_last_vowel(""))  # False
  print(get_last_vowel("abdhfo"))

