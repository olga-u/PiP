# Python errors and exceptions: code guide

Based on the four supplied PDFs: **8.1 Overview**, **8.2 Handling Exceptions**, **8.3 Custom Exceptions**, and **TW-11 Lecture 8 — Errors and Exceptions — Python**. Repeated examples are combined. Code indentation and broken special-method names in the slides have been corrected.

## Run the code

Save `Python_Exceptions_Explained.py`, open it in your Python editor and run it. No additional packages are required. The default run prints demonstrations without waiting for user input.

```bash
python Python_Exceptions_Explained.py
```

To also try the favorite-number and favorite-color exercises:

```bash
python Python_Exceptions_Explained.py --interactive
```

For the number exercise, try `carrot`, then `0`, then `4`. The first raises ValueError, the second raises ZeroDivisionError, and the third prints `0.5` and ends the loop. For colors, try `abc`, then `blue`.

## What each Python term means

| Code | Explanation |
|---|---|
| `try:` | Execute these statements, watching for exceptions that the handlers can handle. |
| `except ValueError:` | Handle ValueError from the associated try block. |
| `except ValueError as error:` | Also give the exception object the temporary name `error`. |
| `else:` | Execute after the try block completes normally. |
| `finally:` | Execute as control leaves the try statement, including when an exception propagates. Useful for cleanup. |
| `raise ValueError("message")` | Create and raise an exception; ordinary execution stops at that point. |
| `raise` | Re-raise the exception currently being handled. |
| `raise RuntimeError(...) from cause` | Raise a new exception and explicitly link the original cause. |
| `while True:` | Keep repeating until a break, return or escaping exception ends the loop. |
| `break` | Leave the nearest loop. |
| `pass` | Do nothing; provides a valid body for an otherwise empty class or block. |
| `class BurgerException(Exception):` | Define a new exception class inheriting Exception behavior. |
| `self` | The particular object on which a method is operating. |
| `__init__` | Initialize a newly created instance. |
| `message=None` | Allow the caller to omit the message argument. |
| `super().__init__(message)` | Initialize the parent Exception part with its message. |
| `__str__` | Return the text used by `str(object)` and usually by `print(object)`. |

## Understanding the main handling pattern

```python
while True:
    user_input = input("Enter your favorite number: ")
    try:
        number = int(user_input)
        print(2 / number)
        break
    except ValueError:
        print("Please enter an integer.")
    except ZeroDivisionError:
        print("Please enter a non-zero integer.")
```

1. `input()` returns text, even when the user types digits.
2. `int()` attempts to convert that text. `"4"` works; `"carrot"` and `"4.5"` do not.
3. If conversion fails, Python skips division and `break`, then runs the ValueError handler.
4. If conversion succeeds but the number is zero, division fails and the ZeroDivisionError handler runs.
5. After either handler, the loop asks again.
6. When both operations succeed, `break` ends the loop.

Only the first matching handler runs for a particular exception. Execution does not resume at the failed statement.

## Where to find each source example

| Material | Function or class in the code | Main lesson |
|---|---|---|
| 8.1 overview and lecture basic errors | `basic_errors` | Missing variables, unavailable items, invalid values and incompatible types. |
| 8.2 steps 4 and 5 | `first_error_exercises` | `arr[42]` fails before division; `arr[2] / 0` fails at division. |
| 8.2 favorite-number progression | `favorite_number` | Completed version catches both conversion and division errors. |
| 8.2 step 9 challenge | `favorite_color_lookup` | Retry a dictionary lookup after KeyError. |
| 8.2 step 11 challenge | `FLOAT_CHALLENGE`, `float_challenge_demo` | Handle NameError before ValueError and stop before using an unassigned result. |
| 8.3 burger example | `BurgerException`, `Burger` | Enforce application rules Python does not know automatically. |
| 8.3 step 7 challenge | `MissingNoException` | Optional custom message and required default message. |
| 8.3 step 8 challenge | `BioSequence` and its three exception classes | Validate DNA/RNA type and allowed letters. |
| 8.3 step 9 challenge | `BankAccount`, `OverdraftException` | Reject overdrafts without changing the balance. |
| Lecture four blocks | `control_flow` | Compare successful and unsuccessful execution paths. |
| Lecture B/C/D example and exception arguments | `hierarchy_and_arguments` | Inheritance, handler order and `.args`. |
| Lecture raising and chaining | `propagation_and_chaining` | Handle a called function's error, re-raise it, or link it to another error. |
| Lecture custom errors | `MyCustomError`, `FileProcessingError` | Store error codes, filenames and line numbers. |
| Lecture file examples | `file_handling` | Handle missing files and invalid content, closing files reliably. |

## The custom-exception exercises explained

**Burger:** Without validation, Python accepts strings such as `"happiness"` as a bun. The constructor checks each ingredient before assigning attributes. Invalid bun, cheese, patty and sauce values produce specific messages. Invalid boolean flags or pickle counts use the default message. Only the first failing check is reached. The added `add_pickles` safeguard prevents invalid additions after construction; ingredient inputs follow the PDF's assumption that they are strings.

**MissingNo:** `MissingNoException()` displays `Glitch detected!`. `MissingNoException("Missing number")` displays the supplied text. A custom exception does not require its own `__init__` or `__str__` unless it needs to change inherited behavior. This solution sets the default through the parent constructor.

**DNA/RNA:** The sequence type is checked first. Each letter is then checked against `ACGT` for DNA or `ACGU` for RNA. For example, DNA `ACGU` fails because `U` is not allowed. These are exact uppercase rules. The exercise does not forbid an empty sequence, so the solution permits it.

**Bank account:** With a balance of `10.0`, withdrawing `25.0` raises OverdraftException before subtraction, leaving `10.0`. Depositing `20.0` then withdrawing `5.0` leaves `25.0`. Withdrawing the exact balance is allowed. This solution follows the exercise and assumes non-negative transaction amounts; rejecting negative amounts is a useful extension.

## Corrections and teaching notes

- A syntax error in the same source file prevents that file from running. A SyntaxError produced later by `compile()` or an imported module can be caught by already-running code. The demonstration uses `compile()` to keep the tutorial runnable.
- The code uses `except (RuntimeError, TypeError, NameError):` style parentheses for multiple exception types, which works across Python 3 versions.
- The float challenge preserves the requested `exit()` spelling. In normal scripts, use `sys.exit()`. The demonstration harness catches SystemExit only to allow subsequent teaching examples to run.
- `Exception` is the base for most ordinary application exceptions. It does not catch KeyboardInterrupt or SystemExit. Avoid catching everything merely to hide a programming bug, such as recursion with no base case.
- Put specific exception handlers before their parent classes. For example, FileNotFoundError must precede OSError when they need different handling.
- Do not return from `finally`: it can override another return value or suppress an exception. Cleanup normally runs on Python control-flow exits; abrupt process termination is outside that guarantee.
- `with open(...)` closes a file automatically. The demonstration uses temporary files so it needs no pre-existing file and leaves no practice files behind.
- Custom error names and exact challenge messages are preserved. The accompanying output file shows a complete non-interactive run.

## Short conceptual answers

**When should we catch an exception?** When we anticipate a failure and know a useful response: retry invalid numeric input, request an existing dictionary key, or explain that a file cannot be opened.

**When should we avoid hiding one?** When it indicates a programming defect we need to correct, such as an unintended infinite recursion. Silently swallowing it makes diagnosis harder.

**Why make the exception message optional?** A caller can use a general default when no extra detail is available and provide a specific explanation when it is.

**Does defining an exception raise it?** No. Defining the class creates a type. Calling the class creates an object. `raise` actually signals the error.
