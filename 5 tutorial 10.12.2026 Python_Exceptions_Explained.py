"""Errors and Exceptions — explained examples from all four supplied PDFs.

Run: python Python_Exceptions_Explained.py
All demonstrations run without asking for input. To practise the interactive
exercises, run: python Python_Exceptions_Explained.py --interactive

Examples deliberately cause errors, then catch the expected error so the next
example can run. Comments and function docstrings explain the code.
"""

import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def heading(title):
    print("\n" + "=" * 60)
    print(title)


# 1. OVERVIEW: syntax errors and runtime exceptions

def basic_errors():
    """An exception interrupts the current operation; a matching except handles it.

    A syntax error in this file would stop it being parsed. Here compile() checks
    a separate string at runtime, allowing us to demonstrate SyntaxError safely.
    """
    heading("1. Syntax errors and common exceptions")
    try:
        compile('if True\n    print("Hello")', '<example>', 'exec')
    except SyntaxError:
        print("SyntaxError: the if statement needs a colon.")

    # Correct syntax:
    if True:
        print("Hello")

    try:
        print(10 * (1 / 0))
    except ZeroDivisionError as error:
        # 'as error' gives a name to the exception object, not the calculation.
        print("ZeroDivisionError:", error)
    try:
        print(4 + spam * 3)  # spam has never been defined.
    except NameError as error:
        print("NameError:", error)
    try:
        print('2' + 2)  # A string and an integer cannot be concatenated.
    except TypeError as error:
        print("TypeError:", error)
    try:
        int("carrot")  # str is accepted, but this string is not an integer.
    except ValueError as error:
        print("ValueError:", error)
    try:
        chips = []
        print(chips[0])  # The empty-bag analogy: no first element exists.
    except IndexError as error:
        print("IndexError:", error)
    try:
        print({"blue": "calm"}["purple"])
    except KeyError as error:
        print("KeyError:", error)


# 2. HANDLING EXCEPTIONS (8.2)

def first_error_exercises():
    """Python must obtain arr[ind] before it can divide that value by den."""
    heading("2. Which exception happens first?")
    arr = [1, 2, 3]
    den = 0
    for ind in (42, 2):
        try:
            print(arr[ind] / den)
        except IndexError:
            print("ind = 42: IndexError; division is never reached.")
        except ZeroDivisionError:
            print("ind = 2: arr[2] is 3, then 3 / 0 raises ZeroDivisionError.")


def favorite_number():
    """Final version of the favorite-number example: retry both expected errors.

    input() returns text. int() converts integer text such as '4' into 4.
    while True repeats until break executes. On an exception, the remaining
    statements in try (including break) are skipped, so the loop repeats.
    """
    while True:
        user_input = input("Enter your favorite number: ")
        try:
            user_input_integer = int(user_input)
            print("Two divided by your favorite number is", 2 / user_input_integer)
            break
        except ValueError:
            print("That wasn't a valid number! Try again.")
        except ZeroDivisionError:
            print("Sorry, your favorite number can't be zero. Get creative!")


def favorite_color_lookup(color_to_personality, favorite_color):
    """Solution to 8.2 step 9; the two starting variables become parameters.

    Dictionary square brackets look up a key and raise KeyError if absent.
    The example mapping is a classroom illustration, not a personality test.
    """
    while True:
        try:
            personality = color_to_personality[favorite_color]
            break
        except KeyError:
            print("Not a valid color!")
            favorite_color = input("Enter your favorite color: \n")
    print("Your favorite color is associated with being " + personality + "!")


# Exact challenge structure for 8.2 step 11 (paste into its supplied starter).
# It is kept as a string because exit() would terminate this complete tutorial.
FLOAT_CHALLENGE = '''try:
    float_val = float(possible_float)
except NameError:
    print("No variable with that name exists!")
    exit()
except ValueError:
    print("That's not a valid float!")
    exit()
print(float_val)
'''
# The platform explicitly requests exit(), not exit(1). For ordinary scripts,
# prefer sys.exit(). Exit prevents printing an unassigned float_val.
# None or a list could raise TypeError, but that is outside this exercise's cases.


def float_challenge_demo():
    """Run the exact challenge with valid, invalid and missing variables."""
    heading("3. Float conversion challenge")
    for namespace in ({"possible_float": "3.5"},
                      {"possible_float": "meep"}, {}):
        print("Starting variables:", namespace)
        try:
            exec(FLOAT_CHALLENGE, {**namespace, "exit": sys.exit})
        except SystemExit:
            # Only the teaching harness catches this to run the next example.
            pass


# 3. CUSTOM EXCEPTIONS (8.3)

class BurgerException(Exception):
    """Invalid burger ingredients; message is optional."""

    def __init__(self, message=None):
        # self is the exception object currently being initialized.
        self.message = message
        # Initialize the parent Exception class and its .args tuple.
        super().__init__(message)

    def __str__(self):
        # print(error) and str(error) use this method; it must return a string.
        if self.message is None:
            return "You cannot have a burger with these ingredients."
        return str(self.message)


class Burger:
    def __init__(self, bun, cheese, patty, sauce, lettuce, tomato, num_pickles):
        # Validate first. raise stops __init__; no completed object is returned.
        if bun not in {"brioche", "sesame seed", "potato", "english muffin"}:
            raise BurgerException("You cannot have a bun made of " + bun)
        if cheese not in {"american", "swiss", "cheddar", "provolone", "pepperjack"}:
            raise BurgerException("You cannot have " + cheese + " as a cheese")
        if patty not in {"beef", "chicken", "veggie"}:
            raise BurgerException("There are no " + patty + " patties")
        if sauce not in {"mayo", "ketchup", "mustard", "secret"}:
            raise BurgerException(sauce + " is not a valid sauce")
        if type(lettuce) is not bool or type(tomato) is not bool:
            raise BurgerException()
        # Exact type checking rejects True/False as pickle counts, although
        # bool is a subclass of int. 'or' short-circuits before comparing strings.
        if type(num_pickles) is not int or num_pickles < 0:
            raise BurgerException()
        self.bun = bun
        self.cheese = cheese
        self.patty = patty
        self.sauce = sauce
        self.lettuce = lettuce
        self.tomato = tomato
        self.num_pickles = num_pickles

    def add_pickles(self, number):
        # Added safeguard: the PDF's original method allowed invalid additions.
        if type(number) is not int or number < 0:
            raise BurgerException("Added pickles must be a non-negative integer.")
        self.num_pickles += number

    def describe_burger(self):
        print("This burger has a", self.bun, "bun with a", self.patty, "patty.")
        print("It's drizzled with a delicious", self.sauce, "sauce.")
        if self.lettuce:
            print("There is a bed of lettuce.")
        if self.tomato:
            print("There are fresh tomatoes.")
        if self.num_pickles > 0:
            print("Also, there are exactly", self.num_pickles, "pickles.")

    def __str__(self):
        return f"Bun: {self.bun} Patty: {self.patty} Sauce: {self.sauce}"


class MissingNoException(Exception):
    """8.3 step 7: optional message with the required default."""

    def __init__(self, message=None):
        super().__init__("Glitch detected!" if message is None else message)
        # No __str__ override is required: Exception already displays its message.


class InvalidBioSequenceTypeException(Exception):
    def __init__(self):
        super().__init__("Invalid type!")


class InvalidDNASequenceException(Exception):
    def __init__(self):
        super().__init__("DNA can only be made of A, C, G, and T!")


class InvalidRNASequenceException(Exception):
    def __init__(self):
        super().__init__("RNA can only be made of A, C, G, and U!")


class BioSequence:
    """8.3 step 8: validate the type and each character before storing data.

    As in the exercise, inputs are strings. Lowercase is not silently converted.
    An empty string contains no forbidden characters, so the stated rules allow it.
    """

    def __init__(self, seq_type, sequence):
        if seq_type not in ("DNA", "RNA"):
            raise InvalidBioSequenceTypeException()
        for character in sequence:
            if seq_type == "DNA" and character not in "ACGT":
                raise InvalidDNASequenceException()
            if seq_type == "RNA" and character not in "ACGU":
                raise InvalidRNASequenceException()
        self.seq_type = seq_type
        self.sequence = sequence


class OverdraftException(Exception):
    def __init__(self):
        super().__init__("You are attempting an overdraft!")


class BankAccount:
    """8.3 step 9: exact exercise behavior, assuming non-negative money amounts.

    This is a teaching model. Negative amount validation is an optional extension;
    real financial software normally uses Decimal rather than binary float.
    """

    def __init__(self, balance):
        self.balance = float(balance)

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            # Check BEFORE subtraction: failed withdrawal preserves the balance.
            raise OverdraftException()
        self.balance -= amount


def custom_exercises():
    heading("4. Burger validation")
    burger = Burger("brioche", "pepperjack", "veggie", "ketchup", False, True, 2)
    burger.add_pickles(3)
    print(burger)  # Calls Burger.__str__ automatically.
    burger.describe_burger()
    for args in [
        ("happiness", "heartbeat", "clouds", "ringring", True, True, -10),
        ("brioche", "pepperjack", "veggie", "ketchup", None, True, 0),
        ("brioche", "pepperjack", "veggie", "ketchup", True, True, -1),
    ]:
        try:
            Burger(*args)  # * unpacks the tuple into seven separate arguments.
        except BurgerException as error:
            print(error)

    heading("5. MissingNo challenge")
    for message in (None, "Pokemon number is missing!"):
        try:
            raise MissingNoException(message)
        except MissingNoException as error:
            print(error)

    heading("6. DNA/RNA challenge")
    for seq_type, sequence in [("DNA", "ACGT"), ("RNA", "ACGU"),
                               ("Protein", "ACGT"), ("DNA", "ACGU"),
                               ("RNA", "ACGT")]:
        try:
            bio = BioSequence(seq_type, sequence)
            print("Valid:", bio.seq_type, bio.sequence)
        except (InvalidBioSequenceTypeException, InvalidDNASequenceException,
                InvalidRNASequenceException) as error:
            # Parentheses group different exception types under one handler.
            print(error)

    heading("7. Bank account challenge")
    account = BankAccount(10.0)
    try:
        account.withdraw(25.0)
    except OverdraftException as error:
        print(error)
    print("Balance after failed withdrawal:", account.balance)  # 10.0
    account.deposit(20.0)
    account.withdraw(5.0)
    print("Balance after deposit and withdrawal:", account.balance)  # 25.0


# 4. ADDITIONAL LECTURE EXAMPLES

def control_flow():
    """else means try succeeded; finally performs cleanup on either path."""
    heading("8. try / except / else / finally")
    for text in ("4", "carrot", "0"):
        print("Input:", text)
        try:
            result = 2 / int(text)
        except ValueError:
            print("Invalid integer.")
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        else:
            print("Success:", result)
        finally:
            print("Attempt finished.")
    # Exceptions raised in else or except are not caught by sibling handlers.
    # Avoid return/break/continue in finally: they can suppress pending exceptions.


def hierarchy_and_arguments():
    heading("9. Inheritance and exception arguments")

    class B(Exception):
        pass  # No extra implementation; inherit existing exception behavior.

    class C(B):
        pass

    class D(C):
        pass

    for cls in (B, C, D):
        try:
            raise cls()
        except D:
            print("D")
        except C:
            print("C")
        except B:
            print("B")
    # Output: B, C, D. Putting except B first would print B three times.
    try:
        raise Exception("spam", "eggs")
    except Exception as inst:
        print(type(inst))
        print(inst.args)  # Tuple of constructor arguments: ('spam', 'eggs').
        print(inst)       # Uses the exception's string representation.
        x, y = inst.args
        print("x =", x)
        print("y =", y)


def propagation_and_chaining():
    heading("10. Function errors, re-raising and chaining")

    def this_fails():
        return 1 / 0

    try:
        this_fails()
    except ZeroDivisionError as error:
        print("Handling run-time error:", error)

    try:
        try:
            raise NameError("HiThere")
        except NameError:
            print("An exception flew by!")
            raise  # Re-raise the SAME active exception to an outer handler.
    except NameError as error:
        print("Outer handler:", error)

    try:
        try:
            raise ConnectionError("Connection refused")
        except ConnectionError as cause:
            raise RuntimeError("Failed to open database") from cause
    except RuntimeError as error:
        print(error)
        print("Original cause:", error.__cause__)
    # 'from cause' explicitly links errors; an unhandled traceback shows both.
    # An exception raised inside except without 'from' has implicit context.
    try:
        try:
            int("abc")
        except ValueError:
            raise RuntimeError("Invalid supplied value") from None
    except RuntimeError as error:
        print(error)
        print("Hide earlier traceback context:", error.__suppress_context__)
    # from None hides earlier context in traceback display; it does not fix it.


class MyCustomError(Exception):
    """Lecture example with a message and optional additional error code."""

    def __init__(self, message, error_code=None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code

    def __str__(self):
        if self.error_code is None:
            return str(self.message)
        return f"{self.message} (Error Code: {self.error_code})"


class FileProcessingError(Exception):
    """Stores useful context in addition to the ordinary exception message."""

    def __init__(self, message, filename, lineno):
        super().__init__(message)
        self.message = message
        self.filename = filename
        self.lineno = lineno

    def __str__(self):
        return f"{self.message} in {self.filename} at line {self.lineno}"


def lecture_custom_errors():
    heading("11. Custom exceptions with additional attributes")
    print(MyCustomError("This is a custom error message"))
    print(MyCustomError("Invalid operation", 400))

    def divide(a, b):
        if b == 0:
            raise MyCustomError("Division by zero is not allowed")
        return a / b

    print("Valid division:", divide(10, 2))
    try:
        divide(10, 0)
    except MyCustomError as error:
        print("Caught an error:", error)
    try:
        raise FileProcessingError("Syntax error", "example.txt", 13)
    except FileProcessingError as error:
        print("Caught an error:", error)
        print("Filename attribute:", error.filename)


def file_handling():
    """Self-contained adaptation of the lecture's file-reading examples."""
    heading("12. Files, cleanup and expected errors")
    # TemporaryDirectory creates disposable teaching files and cleans them up.
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        (folder / "valid.txt").write_text("42\n", encoding="utf-8")
        (folder / "invalid.txt").write_text("hello\n", encoding="utf-8")
        for name in ("valid.txt", "invalid.txt", "missing.txt"):
            try:
                # with closes the file even if conversion raises an exception.
                with (folder / name).open(encoding="utf-8") as file:
                    number = int(file.readline().strip())
            except FileNotFoundError:
                print(name, "does not exist.")
            except OSError as error:
                print("OS error:", error)
            except ValueError:
                print(name, "does not start with an integer.")
            else:
                print(name, "contains", number)
        # Specific FileNotFoundError must precede its parent class OSError.


def main():
    basic_errors()
    first_error_exercises()
    float_challenge_demo()
    custom_exercises()
    control_flow()
    hierarchy_and_arguments()
    propagation_and_chaining()
    lecture_custom_errors()
    file_handling()
    if "--interactive" in sys.argv:
        heading("13. Interactive exercises")
        favorite_number()
        colors = {"blue": "calm", "yellow": "energetic", "red": "passionate"}
        favorite_color_lookup(colors, input("Enter your favorite color: \n"))


# Run demos only when this file is executed, not when its classes are imported.
if __name__ == "__main__":
    main()
