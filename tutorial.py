####################################
#TUTORIAL MATERIAL 2 DECEMBER 2026
####################################
# def hello(a, b):
#     print("hello")
#     print(a)
#     print(b)

# hello(5, 10)

# def age(year):
#     return 2026-year

# from datetime import datetime
# datetime.now().year

# def year_now():
#     return datetime.now().year

# def age(birth_year):
#     return year_now() - birth_year

# # print(year_now())  # 2026
# # print(age(2000))   # 26

# # Temporary dummy function for local testing ONLY (delete before submitting!)
def encrypt(s):
    return 2
#######

# def encrypted_print(s):


#     count = encrypt(s)
#     for _ in range(count):
#         print("ENCRYPTED")

# encrypted_print("xyz")
# ##############
# lambda arguments : expression

def square(x):
    return x**2


square = lambda x: x**2

# # print(square(5))  # 25

# answer = lambda values: sum(values)/len(values) if len(values) > 0 else 0

greet = lambda name="Guest": f"Hello, {name}!"
print(greet())       # Output: Hello, Guest!
print(greet("Ali"))  # Output: Hello, Ali!

# def greet1(name="Guest"):
#     return f"Hello, {name}!"

# greet2 = lambda name1, name2: f"Hello, {name1} and {name2}!"
# print(greet2("Ali", "Sara"))  # Output: Hello, Ali and Sara!

# #DEFAULT PARAMETERS
# def greet3(name1="Guest1", name2="Guest2"):
#     return f"Hello, {name1} and {name2}!"


# def rev_string(text):
#     # [::-1] reads the string from the end back to the beginning.
#     print(text[::-1])

# print('test'[2::-1])

################
import random
import string

def generate_string(length: int) -> str:
    # Picks random lowercase letters for the specified length
    letters = string.ascii_lowercase
    print(letters)
    return ''.join(random.choice(letters) for _ in range(length))

def output_vowel_freq(text: str) -> float:
    # Guard against empty strings to prevent ZeroDivisionError
    if not text:
        return 0.0
    
    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for char in text if char in vowels)
    return vowel_count / len(text)

# Example usage
num = 4
generated_str = generate_string(num)
vowel_freq = output_vowel_freq(generated_str)

######################

def calculate_regular_pay(hours=40, hourly_rate):
    regular_hours = min(hours, 40)
    return regular_hours * hourly_rate

def calculate_overtime_pay(hours, hourly_rate):
    if hours > 40:
        overtime_hours = hours - 40
        return overtime_hours * (hourly_rate * 1.5)
    return 0

def calculate_total_pay(hours, hourly_rate):
    base = calculate_regular_pay(hours, hourly_rate)
    overtime = calculate_overtime_pay(hours, hourly_rate)
    return base + overtime

# print(calculate_total_pay(45, 20))  # Output: 800 + 150 = 950.0

# #NUMBER OF PARAMETERS
#args
def output_var_args(param1, *args):
    print(param1)
    for value in args:
        print(value)
output_var_args("a", "b", "c")
output_var_args("a", "b", "c", "d", "e", "f")

# # "a" is printed only once because param1 grabs the first argument ("a"), leaving only "b" and "c" inside *args for the loop.

# #kwargs
# def output_var_kwargs(param1, **kwargs):
#     print(param1)
#     for key, arg in kwargs.items():
#         print(key, arg)
# output_var_kwargs("a", x="b", y="c")

# #examples

# def calculate_total(*prices):
#     total = 0
#     for price in prices:
#         total += price
#     return total

# print(calculate_total(10, 20))           # Output: 30
# print(calculate_total(5, 15, 30, 50))    # Output: 100

# def create_profile(name, **details):
#     print(f"Customer: {name}")
#     for field, value in details.items():
#         print(f"  {field}: {value}")

# create_profile("Ali", city="Tashkent", vip=True)
# # Output:
# # Customer: Ali
# #   city: Tashkent
# #   vip: True

# create_profile("Zarina", phone="+998901234567")
# # Output:
# # Customer: Zarina
# #   phone: +998901234567


# def student_report(name, *scores, **notes):
#     avg = sum(scores) / len(scores) if scores else 0
#     print(f"Student: {name}, Average: {avg}")
    
#     for key, val in notes.items():
#         print(f" {key}: {val}")

# student_report("Bobur", 85, 90, 95, Attendance="100%", Status="Passed")
# # Output:
# # Student: Bobur,  Average: 90.0
# #   Attendance: 100%
# #   Status: Passed


# def countdown(n):
#     if n == 0:               # Base case: stop when we reach 0
#         print("Blast off!")
#         return
#     print(n)
#     countdown(n - 1)         # Recursive case: count down from the next smaller number

# countdown(3)

# #RECURSION VS ITERATION
# #recursion
# def reverse_rec(text):
#     if len(text) <= 1:  # Base case
#         return text
#     return text[-1] + reverse_rec(text[:-1])

# print(reverse_rec("hello"))  # Output: olleh

# #iteration
# def reverse_iter(text):
#     result = ""
#     for char in text:
#         result = char + result
#     return result

# print(reverse_iter("hello"))  # Output: olleh

# # You use recursion because for tree-like, nested, or branching problems, 
# # it turns dozens of lines of confusing loop-and-stack management into 4–5 lines of clean, readable code.
# # While simple beginner examples (like reversing a string or summing a list) look better with loops,
# # real-world software constantly deals with data where you don't know how many levels deep it goes.



# # ==============================================================================
# # RECURSION VS. ITERATION: WHEN TO USE WHICH
# # ==============================================================================

# # 1. FLAT SEQUENCES (lists of prices, counting 1 to 100, reading lines in a file)
# #    -> Best choice: ITERATION (for / while loops)
# #    -> Why: Faster, uses less memory, and never hits recursion limits.

# # 2. BRANCHING / NESTED DATA (folder trees, company org charts, JSON, website menus)
# #    -> Best choice: RECURSION (a function calling itself)
# #    -> Why: Matches the nested shape of the data naturally; avoids manually
# #            managing "to-do" stacks or writing messy nested loops.

# # NOTE ON SAFETY LIMITS:
# # Python stops recursion at ~1,000 levels to protect memory.
# # Real-world trees (folders, menus, org charts) are usually only 5-20 levels deep,
# # so recursion is completely safe and much easier to read for those tasks.

# # ==============================================================================
# # PYTHON FUNCTIONS CHEAT SHEET: *args, **kwargs, AND lambda
# # ==============================================================================

# # 1. *args (Arbitrary Positional Arguments)
# #    -> What it does: Collects any number of extra UNNAMED values into a TUPLE.
# #    -> Example call: total(10, 20, 30)  -->  args = (10, 20, 30)
# #    -> Loop style:   for item in args:

# # 2. **kwargs (Arbitrary Keyword Arguments)
# #    -> What it does: Collects any number of extra NAMED (key=value) pairs into a DICTIONARY.
# #    -> Example call: profile(city="Tashkent", vip=True)  -->  kwargs = {'city': 'Tashkent', 'vip': True}
# #    -> Loop style:   for key, value in kwargs.items():

# # 3. STRICT PARAMETER ORDER RULE
# #    -> Always write parameters in this exact order:
# #       def my_func(regular_param, *args, **kwargs):

# # 4. lambda (Anonymous One-Line Function)
# #    -> Syntax:       lambda arguments: single_expression
# #    -> Best use:     Short, throwaway rules passed inside sorted(), map(), or filter().
# #                     Example: sorted(items, key=lambda x: x["price"])
# #    -> Rule of thumb: Runs at the exact same speed as 'def'. If you want to name and
# #                      reuse a function, always use 'def' instead of assigning a lambda.

