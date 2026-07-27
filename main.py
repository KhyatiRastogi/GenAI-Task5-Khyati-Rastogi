#Task 1: Using math_utils module
#using 'import math_utils'

import math_utils
print("using 'import math_utils'")
addition = math_utils.add(3,5)
subtraction = math_utils.subtract(10,4)
square_of_number = math_utils.square(4)

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Square of 4: {square_of_number}")

#using 'from math_utils import square'

from math_utils import square
print("using 'from math_utils import square'")

squaring = square(5)
print(f"Square of 5: {squaring}")

from math_utils import add
print("Addition of 3 and 9: ",add(3,9))

from math_utils import subtract
print("substraction of 10 and 4 :",subtract(10,4))

#Task 2: Using string_utils module

import string_utils

text = 'This is the assignment for modules'

capitalized_text = string_utils.capitalize_words(text)
reversed_text = string_utils.reverse_string(text)
word_count = string_utils.word_count(text)

print("Capitalized Text: ", capitalized_text)
print("Reversed Text: ", reversed_text)
print("Word Count: ", word_count)

#Task 4 : Importing the package in main.py

import shop_package.discount as disc
from shop_package import calculate_total   #calling function directly from package
from shop_package import apply_tax

print("Apply Discount: ",disc.apply_discount(1000,10))
print("Calculate total price: ",calculate_total([100,200,300]))
print("Flat discount: ",disc.flat_discount(300))
print("Apply tax: ",apply_tax(400))







