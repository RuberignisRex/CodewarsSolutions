# Solution: Codewars Even or Odd
def even_or_odd(number):
    if number % 2 == 0:
        return("Even")
    else:
        return("Odd")
    

#  Solution: Codewars Number to String
def number_to_string(num):
    return str(num)


# Solution: Codewars Remove spaces
def no_space(x):
    return x.replace(" ", "")


# Solution: Codewars Count Vowels
def get_count(sentence):
    return sum(1 for char in sentence if char in "aeiouAEIOU")