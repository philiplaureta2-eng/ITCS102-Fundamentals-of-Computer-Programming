
import os
import time
import random


# ------------------------------------------------------------
# PART 1 - SMALL SCREEN AND DISPLAY FUNCTIONS
# ------------------------------------------------------------

APP_NAME = "ITCS 102 FINALS PROJECT - INTERACTIVE MENU INTERFACE"
LINE = "=" * 58


def clear_screen():
    """Clear the terminal when the operating system allows it."""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def pause():
    """Wait for the user before showing another page."""
    input("\nPress ENTER to continue...")


def print_line():
    print("-" * 58)


def heading(title):
    clear_screen()
    print(LINE)
    print(" " + title.upper())
    print(LINE)


def slow_message(message):
    """A small typing effect for short welcome messages."""
    for letter in message:
        print(letter, end="", flush=True)
        time.sleep(0.012)
    print()


def loading():
    """A short loading animation. It is kept brief on purpose."""
    print("Opening reviewer", end="", flush=True)
    for number in range(3):
        time.sleep(0.18)
        print(".", end="", flush=True)
    print("\n")


def ask_number(prompt, minimum=None, maximum=None):
    """Ask for a whole number and repeat if the answer is invalid."""
    while True:
        answer = input(prompt)
        try:
            number = int(answer)
            if minimum is not None and number < minimum:
                print("Please enter a number of at least", minimum)
            elif maximum is not None and number > maximum:
                print("Please enter a number not greater than", maximum)
            else:
                return number
        except ValueError:
            print("Please enter a whole number.")


def ask_float(prompt):
    """Ask for a number that may contain a decimal point."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number. Try again.")


def ask_yes_no(prompt):
    """Return True for yes and False for no."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["yes", "y"]:
            return True
        if answer in ["no", "n"]:
            return False
        print("Please answer yes or no.")


def show_code(title, code, explanation, output=None):
    heading(title)
    print(explanation)
    print("\nExample code:")
    print_line()
    print(code)
    print_line()
    if output is not None:
        print("Sample output:")
        print(output)
    pause()


def show_note(title, note):
    heading(title)
    print(note)
    pause()


def invalid_choice():
    print("\nThat option is not in the menu.")
    pause()


# ------------------------------------------------------------
# PART 2 - LESSON LIBRARY
# Each lesson contains a title, explanation, code and output.
# ------------------------------------------------------------

LESSONS = {
    "Getting Started": [
        {
            "title": "Activity 1 - Name and Program",
            "explanation": "The first activity prints a student's name and program many times. "
                           "It is a basic exercise in displaying text.",
            "code": 'print("VENN MARC GUMIAL")\n'
                    'print("BACHELOR OF SCIENCE IN INFORMATION TECHNOLOGY")',
            "output": "VENN MARC GUMIAL\nBACHELOR OF SCIENCE IN INFORMATION TECHNOLOGY"
        },
        {
            "title": "Activity 2 - Hello World",
            "explanation": "The print() function displays a message on the screen.",
            "code": 'print("Hello World")',
            "output": "Hello World"
        },
        {
            "title": "Activity 3 - Variables and Data Types",
            "explanation": "A variable stores a value. Common beginner data types are "
                           "int, float, str and bool.",
            "code": 'age = 18\nheight = 1.70\nname = "Alex"\nis_student = True\n'
                    'print(age, height, name, is_student)',
            "output": "18 1.7 Alex True"
        },
        {
            "title": "Activity 4 - Escape Sequences",
            "explanation": "Escape sequences add special formatting inside strings. "
                           "\\\\n makes a new line, \\\\t adds a tab, and \\\\\\\\ prints a backslash.",
            "code": 'print("First line\\nSecond line")\n'
                    'print("Name:\\tAlex")\n'
                    'print("C:\\\\Users\\\\Student")',
            "output": "First line\nSecond line\nName:\tAlex\nC:\\Users\\Student"
        },
        {
            "title": "Activity 5 - Input",
            "explanation": "input() asks the user to type something. Its result is a string.",
            "code": 'name = input("What is your name? ")\n'
                    'print("Hello", name)',
            "output": "What is your name? Alex\nHello Alex"
        },
        {
            "title": "Activity 6 - Type Conversion and type()",
            "explanation": "Use int() for whole numbers and float() for decimal numbers. "
                           "type() tells you the data type of a value. Avoid eval() for user input.",
            "code": 'number = int(input("Enter a number: "))\n'
                    'print(type(number))',
            "output": "Enter a number: 12\n<class 'int'>"
        },
        {
            "title": "Activity 7 - Arithmetic and Assignment",
            "explanation": "Arithmetic operators perform calculations. Assignment operators "
                           "update a variable's value.",
            "code": 'x = 10\ny = 3\nprint(x + y)\nprint(x - y)\n'
                    'print(x * y)\nprint(x / y)\nprint(x // y)\nprint(x % y)\n'
                    'x += 2\nprint(x)',
            "output": "13\n7\n30\n3.3333333333333335\n3\n1\n12"
        },
        {
            "title": "Activity 8 - Joining Strings",
            "explanation": "Strings can be joined using + or +=. This activity collects "
                           "several hobbies and stores them in one string.",
            "code": 'hobbies = ""\nhobbies += input("First hobby: ") + ", "\n'
                    'hobbies += input("Second hobby: ") + ", "\n'
                    'print("My hobbies are:", hobbies)',
            "output": "First hobby: Reading\nSecond hobby: Gaming\nMy hobbies are: Reading, Gaming,"
        },
        {
            "title": "Activity 9 - Relational Operators",
            "explanation": "Relational operators compare values. The result is True or False.",
            "code": 'a = 3\nb = 2\nprint(a < b)\nprint(a > b)\n'
                    'print(a <= b)\nprint(a >= b)\nprint("cat" == "cat")\n'
                    'print("cat" != "dog")',
            "output": "False\nTrue\nFalse\nTrue\nTrue\nTrue"
        },
    ],
    "Conditions and Decisions": [
        {
            "title": "Activity 10 - If and Else with Login",
            "explanation": "An if statement runs code when a condition is true. "
                           "else handles the other result. and requires both conditions.",
            "code": 'username = "Venn"\npassword = "Marc"\n'
                    'if username == "Venn" and password == "Marc":\n'
                    '    print("Login correct")\nelse:\n'
                    '    print("Access denied")',
            "output": "Login correct"
        },
        {
            "title": "Activity 11 - Password Input",
            "explanation": "getpass can hide a password while the user types it in a terminal.",
            "code": 'from getpass import getpass\n'
                    'password = getpass("Password: ")\n'
                    'if password == "Marc":\n    print("Welcome")\n'
                    'else:\n    print("Access denied")',
            "output": "Password: [hidden]\nWelcome"
        },
        {
            "title": "Activity 12 - Age Groups",
            "explanation": "Use if, elif and else to select one age group. "
                           "The order of conditions matters.",
            "code": 'age = int(input("Age: "))\n'
                    'if age <= 5:\n    print("INFANT")\n'
                    'elif age <= 12:\n    print("KID")\n'
                    'elif age <= 15:\n    print("PRE-TEEN")\n'
                    'elif age <= 19:\n    print("TEENAGER")\n'
                    'elif age <= 29:\n    print("EARLY ADULTHOOD")\n'
                    'else:\n    print("ADULT")',
            "output": "Age: 18\nTEENAGER"
        },
        {
            "title": "Activity 13 - Nested Conditions and Loan Check",
            "explanation": "Nested if statements place one decision inside another. "
                           "A loan example can check age, employment, credit score and income.",
            "code": 'age = 22\nemployed = True\ncredit_score = 760\nincome = 50000\n'
                    'if age >= 21 and employed:\n'
                    '    if credit_score >= 750:\n'
                    '        if income >= 40000:\n'
                    '            print("Interest rate: 4.5%")\n'
                    '        else:\n            print("Interest rate: 5.0%")\n'
                    '    elif credit_score >= 600:\n'
                    '        print("Review collateral")\n'
                    '    else:\n        print("Credit score too low")\n'
                    'else:\n    print("Baseline criteria failed")',
            "output": "Interest rate: 4.5%"
        },
    ],
    "Loops and Repetition": [
        {
            "title": "Activity 14 - Counting Backward",
            "explanation": "A for loop repeats for each value in range(). "
                           "The stop value is not included.",
            "code": 'for number in range(20, 0, -1):\n'
                    '    print(number, "- Odd")',
            "output": "20 - Odd\n19 - Odd\n...\n1 - Odd"
        },
        {
            "title": "Activity 15 - Nested For Loops",
            "explanation": "A loop inside another loop is called a nested loop. "
                           "The inner loop completes for each outer-loop turn.",
            "code": 'for row in range(1, 4):\n'
                    '    for column in range(1, 3):\n'
                    '        print("*", end="")\n    print()',
            "output": "**\n**\n**"
        },
        {
            "title": "Activity 16 - Triangle Pattern",
            "explanation": "Nested loops can print shapes. The number of stars changes "
                           "with each row.",
            "code": 'for row in range(1, 6):\n'
                    '    for column in range(row):\n'
                    '        print("*", end=" ")\n    print()',
            "output": "*\n* *\n* * *\n* * * *\n* * * * *"
        },
        {
            "title": "Activity 18 - Boolean and While Loop",
            "explanation": "A while loop repeats while its condition is True. "
                           "break exits the loop and continue skips to the next turn.",
            "code": 'running = True\nwhile running:\n'
                    '    answer = input("Continue? ").lower()\n'
                    '    if answer == "yes":\n        print("Continuing")\n'
                    '    else:\n        print("Stopping")\n        break',
            "output": "Continue? yes\nContinuing\nContinue? no\nStopping"
        },
        {
            "title": "Activity 19 - Login Attempts",
            "explanation": "A while loop can repeat a login form until the correct "
                           "username and password are entered.",
            "code": 'correct_user = "user1"\ncorrect_pass = "SSNA"\n'
                    'logged_in = False\nattempts = 0\n'
                    'while not logged_in:\n'
                    '    user = input("Username: ")\n'
                    '    password = input("Password: ")\n'
                    '    if user == correct_user and password == correct_pass:\n'
                    '        logged_in = True\n        print("Login successful")\n'
                    '    else:\n        attempts += 1\n        print("Try again")',
            "output": "Username: user1\nPassword: SSNA\nLogin successful"
        },
        {
            "title": "Activity 20 - Collecting Anime Titles",
            "explanation": "A list can collect values while a loop is running. "
                           "append() adds a new item to the end.",
            "code": 'anime = []\nkeep_going = True\n'
                    'while keep_going:\n'
                    '    title = input("Anime title: ")\n'
                    '    anime.append(title)\n'
                    '    keep_going = input("Add another? ").lower() == "yes"\n'
                    'print(anime)',
            "output": "Anime title: Naruto\nAdd another? no\n['Naruto']"
        },
    ],
    "Lists, Dictionaries and Functions": [
        {
            "title": "Activity 17 - Lists and Slicing",
            "explanation": "A list stores several values. Indexes start at zero. "
                           "Slicing uses list[start:stop] and does not include stop.",
            "code": 'friends = ["Lipata", "Roncale", "Guimba"]\n'
                    'friends.append("Alex")\nprint(friends)\n'
                    'print(friends[2])\nprint(friends[0:3])\n'
                    'print(friends[-1])',
            "output": "['Lipata', 'Roncale', 'Guimba', 'Alex']\nGuimba\n"
                      "['Lipata', 'Roncale', 'Guimba']\nAlex"
        },
        {
            "title": "Activity 22 - Multiple Dimensional Lists and Dictionaries",
            "explanation": "A dictionary stores key-value pairs. Dictionaries can be placed "
                           "inside lists or other dictionaries to organize related data.",
            "code": 'character = {\n    "name": "Shikamaru",\n'
                    '    "description": "The genius of Konoha",\n'
                    '    "skill": "Shadow Possession Jutsu"\n}\n'
                    'print(character["name"])\nprint(character["skill"])',
            "output": "Shikamaru\nShadow Possession Jutsu"
        },
        {
            "title": "Activity 23 - Defining and Calling Functions",
            "explanation": "A function is a named block of code. Parameters receive values "
                           "and return sends a result back to the caller.",
            "code": 'def greet(name):\n    print("Hi", name)\n\n'
                    'def factorial(number):\n    answer = 1\n'
                    '    for value in range(1, number + 1):\n'
                    '        answer = answer * value\n    return answer\n\n'
                    'greet("Alex")\nprint(factorial(5))',
            "output": "Hi Alex\n120"
        },
        {
            "title": "Activity 24 - Importing Functions",
            "explanation": "A Python file can be imported into another file. "
                           "This allows functions to be reused instead of copied.",
            "code": 'from activity23 import factorial, greet_me, box\n'
                    'print(factorial(5))\ngreet_me("Alex")',
            "output": "120\nhi Alex"
        },
        {
            "title": "Activity 25 - Nested Anime Database",
            "explanation": "This activity uses nested dictionaries for anime categories, "
                           "series and characters. It also practices search, add and count functions.",
            "code": 'anime = {\n    "Old Anime": {\n'
                    '        "One Piece": {\n'
                    '            "Luffy": ["Straw Hat captain", "Rubber body"]\n'
                    '        }\n    }\n}\n'
                    'print(anime["Old Anime"]["One Piece"]["Luffy"][0])',
            "output": "Straw Hat captain"
        },
    ],
    "Practical Programs": [
        {
            "title": "Activity 21 - Jeepney Simulator",
            "explanation": "The jeepney activity combines lists, a seat limit, a fare total, "
                           "and a menu. Passengers can board and leave.",
            "code": 'passengers = []\nseats = 6\nfare = 13\n'
                    'name = input("Passenger name: ")\n'
                    'if len(passengers) < seats:\n'
                    '    passengers.append(name)\n'
                    '    print(name, "boarded")\n'
                    'else:\n    print("PUNO NA!")',
            "output": "Passenger name: Alex\nAlex boarded"
        },
        {
            "title": "Code Challenge 2 - Banknote Breakdown",
            "explanation": "Use integer division // to find how many bills fit into an amount. "
                           "Use remainder % to find what is left.",
            "code": 'amount = 19863\nbills = [1000, 500, 200, 100, 50, 20, 10, 5, 1]\n'
                    'for bill in bills:\n'
                    '    count = amount // bill\n'
                    '    amount = amount % bill\n'
                    '    print(bill, "-", count)',
            "output": "1000 - 19\n500 - 1\n200 - 1\n100 - 1\n50 - 1\n20 - 0\n10 - 1\n5 - 0\n1 - 3"
        },
        {
            "title": "Code Challenge 3 - Global Freight Calculator",
            "explanation": "This program calculates a shipping fee using weight, distance, "
                           "and shipping options. Conditions select the shipping category.",
            "code": 'weight = 5\ndistance = 80\nexpress = False\ninternational = False\n'
                    'base_cost = weight * 2.50 + distance\n'
                    'if weight <= 2 and distance <= 100 and not express and not international:\n'
                    '    total = 0\n    rate = "Free Shipping"\n'
                    'else:\n    total = base_cost\n    rate = "Standard Shipping"\n'
                    'print(rate, round(total, 2))',
            "output": "Standard Shipping 92.5"
        },
        {
            "title": "Code Challenge 4 - Loan and Interest Approver",
            "explanation": "The loan challenge practices login checks, user input, nested conditions, "
                           "credit score ranges and collateral checks. Use sample credentials only.",
            "code": 'age = 25\nemployed = True\ncredit_score = 760\nincome = 100000\n'
                    'if age >= 21 and employed:\n'
                    '    if credit_score >= 750 and income >= 100000:\n'
                    '        rate = 4.5\n'
                    '        print("Eligible. Rate:", rate)\n'
                    '    else:\n        print("Needs further review")\n'
                    'else:\n    print("Not eligible")',
            "output": "Eligible. Rate: 4.5"
        },
        {
            "title": "Code Challenge 9 - Loan Schedule and Patterns",
            "explanation": "This challenge combines a monthly loan schedule with nested-loop "
                           "patterns. Each month calculates interest, principal and remaining balance.",
            "code": 'loan = 1000\nmonths = 24\nrate = 0.002506\n'
                    'principal = loan / months\nremaining = loan\n'
                    'for month in range(1, months + 1):\n'
                    '    interest = remaining * rate\n'
                    '    payment = principal + interest\n'
                    '    remaining = remaining - principal\n'
                    '    print(month, round(payment, 2), round(remaining, 2))',
            "output": "1 2.92 958.33\n2 2.81 916.67\n... (continues for 24 months)"
        },
    ],
}


# ------------------------------------------------------------
# PART 3 - CODE CHALLENGE REFERENCE
# ------------------------------------------------------------

CHALLENGES = [
    {
        "name": "Challenge 1 - Make a House",
        "topic": "Printing and escape sequences",
        "description": "Print a house shape using text, spaces, tabs and new lines. "
                       "The original activity also placed a short student introduction inside the house.",
        "sample": "       *\n      * *\n     *   *\n    *     *\n   *********"
    },
    {
        "name": "Challenge 2 - Banknote Breakdown",
        "topic": "Arithmetic, // and %",
        "description": "Break a money amount into denominations: 1000, 500, 200, 100, "
                       "50, 20, 10, 5 and 1.",
        "sample": "19863 = 19 x 1000, 1 x 500, 1 x 200, 1 x 100, "
                  "1 x 50, 0 x 20, 1 x 10, 0 x 5, 3 x 1."
    },
    {
        "name": "Challenge 3 - Global Freight Calculator",
        "topic": "Input, arithmetic and conditions",
        "description": "Ask for sender, item, weight, distance, fragile status, international "
                       "status and express status. Calculate the base cost and shipping category.",
        "sample": "Base cost = (weight * 2.50) + distance"
    },
    {
        "name": "Challenge 4 - Bank Loan Approver",
        "topic": "Login and nested if statements",
        "description": "Check login details, age, employment, credit score, annual income "
                       "and collateral before displaying an interest rate.",
        "sample": "A qualified high-credit applicant may receive a sample 4.5% rate."
    },
    {
        "name": "Challenge 5 - Star and Number Patterns",
        "topic": "Nested loops",
        "description": "Print a descending star triangle and an increasing number triangle.",
        "sample": "* * * * *\n* * * *\n* * *\n* *\n*\n1\n1 2\n1 2 3"
    },
    {
        "name": "Challenge 6 - X Pattern",
        "topic": "Nested loops and conditions",
        "description": "Print a diagonal X using two conditions: row equals column, "
                       "or row plus column equals the last index.",
        "sample": "*   *\n * *\n  *\n * *\n*   *"
    },
    {
        "name": "Challenge 7 - Counting Triangle",
        "topic": "Nested loops and counters",
        "description": "Print numbers in rows while increasing one counter after every number.",
        "sample": "1\n2 3\n4 5 6\n7 8 9 10"
    },
    {
        "name": "Challenge 8 - Diamond Pattern",
        "topic": "Nested loops and spacing",
        "description": "Print a diamond by increasing the number of stars and then decreasing it.",
        "sample": "    *\n   * *\n  * * *\n * * * *\n  * * *\n   * *\n    *"
    },
    {
        "name": "Challenge 9 - Loan Schedule and Shapes",
        "topic": "Loops, arithmetic and patterns",
        "description": "Create a payment schedule and print additional patterns with nested loops.",
        "sample": "Month | Payment | Interest | Principal | Remaining Loan"
    },
]


# ------------------------------------------------------------
# PART 4 - REVIEWER TOPICS
# ------------------------------------------------------------

QUICK_NOTES = [
    ("print()", "Displays text or values on the screen."),
    ("input()", "Receives text typed by the user."),
    ("int()", "Converts a value to a whole number."),
    ("float()", "Converts a value to a decimal number."),
    ("str()", "Converts a value to a string."),
    ("type()", "Shows the data type of a value."),
    ("if", "Runs a block when a condition is True."),
    ("elif", "Checks another condition when earlier conditions are False."),
    ("else", "Runs when none of the earlier conditions are True."),
    ("for", "Repeats through a sequence or range."),
    ("while", "Repeats as long as a condition is True."),
    ("break", "Stops the current loop."),
    ("continue", "Skips the rest of the current loop turn."),
    ("append()", "Adds an item to the end of a list."),
    ("remove()", "Removes the first matching item from a list."),
    ("pop()", "Removes and returns an item from a list."),
    ("len()", "Returns the number of items."),
    ("range()", "Creates a sequence of numbers."),
    ("def", "Defines a function."),
    ("return", "Sends a result back from a function."),
    ("import", "Loads code from another Python module."),
    ("and", "True only when both conditions are True."),
    ("or", "True when at least one condition is True."),
    ("not", "Reverses a Boolean value."),
    ("==", "Checks whether two values are equal."),
    ("!=", "Checks whether two values are not equal."),
    ("//", "Divides and rounds down to a whole number."),
    ("%", "Returns the remainder after division."),
    ("**", "Raises a number to a power."),
]


QUIZ_QUESTIONS = [
    {
        "question": "Which function displays a message?",
        "choices": ["input()", "print()", "type()", "range()"],
        "answer": 2,
        "explain": "print() displays information on the screen."
    },
    {
        "question": "What data type is 12?",
        "choices": ["str", "float", "int", "bool"],
        "answer": 3,
        "explain": "12 is a whole number, so it is an int."
    },
    {
        "question": "Which operator checks equality?",
        "choices": ["=", "==", "!=", ">"],
        "answer": 2,
        "explain": "== compares two values. A single = assigns a value."
    },
    {
        "question": "Which keyword starts a conditional?",
        "choices": ["for", "def", "if", "return"],
        "answer": 3,
        "explain": "if starts a conditional statement."
    },
    {
        "question": "Which loop is commonly used with range()?",
        "choices": ["for", "if", "else", "def"],
        "answer": 1,
        "explain": "A for loop can repeat for each number in range()."
    },
    {
        "question": "What does append() do?",
        "choices": ["Sorts a list", "Adds an item", "Deletes a list", "Counts letters"],
        "answer": 2,
        "explain": "append() adds one item at the end of a list."
    },
    {
        "question": "What is the first index in a Python list?",
        "choices": ["1", "-1", "0", "It depends"],
        "answer": 3,
        "explain": "Python list indexing starts at zero."
    },
    {
        "question": "What does break do?",
        "choices": ["Pauses the program", "Ends a loop", "Starts a loop", "Repeats a loop"],
        "answer": 2,
        "explain": "break immediately exits the current loop."
    },
    {
        "question": "Which keyword defines a function?",
        "choices": ["function", "make", "def", "import"],
        "answer": 3,
        "explain": "Python uses def to define a function."
    },
    {
        "question": "What does len(my_list) return?",
        "choices": ["The first item", "The list type", "The number of items", "The last item"],
        "answer": 3,
        "explain": "len() returns the number of items in a sequence."
    },
    {
        "question": "What is 17 // 5?",
        "choices": ["3", "3.4", "2", "5"],
        "answer": 1,
        "explain": "Floor division returns 3."
    },
    {
        "question": "What is 17 % 5?",
        "choices": ["3", "2", "5", "0"],
        "answer": 2,
        "explain": "17 divided by 5 leaves a remainder of 2."
    },
]


# ------------------------------------------------------------
# PART 5 - LESSON MENU FUNCTIONS
# ------------------------------------------------------------

def list_lesson_categories():
    heading("Lesson Categories")
    categories = list(LESSONS.keys())
    for index in range(len(categories)):
        print(str(index + 1) + ". " + categories[index])
    print(str(len(categories) + 1) + ". Back")
    return categories


def browse_lessons():
    while True:
        categories = list_lesson_categories()
        choice = ask_number("\nChoose a category: ", 1, len(categories) + 1)
        if choice == len(categories) + 1:
            return
        category = categories[choice - 1]
        lessons = LESSONS[category]
        while True:
            heading(category)
            for index, lesson in enumerate(lessons, start=1):
                print(str(index) + ". " + lesson["title"])
            print(str(len(lessons) + 1) + ". Back")
            lesson_choice = ask_number("\nChoose a lesson: ", 1, len(lessons) + 1)
            if lesson_choice == len(lessons) + 1:
                break
            lesson = lessons[lesson_choice - 1]
            show_code(
                lesson["title"],
                lesson["code"],
                lesson["explanation"],
                lesson["output"]
            )


def browse_challenges():
    while True:
        heading("Code Challenge Reviewer")
        for index, challenge in enumerate(CHALLENGES, start=1):
            print(str(index) + ". " + challenge["name"])
        print(str(len(CHALLENGES) + 1) + ". Back")
        choice = ask_number("\nChoose a challenge: ", 1, len(CHALLENGES) + 1)
        if choice == len(CHALLENGES) + 1:
            return
        challenge = CHALLENGES[choice - 1]
        heading(challenge["name"])
        print("Topic:", challenge["topic"])
        print_line()
        print(challenge["description"])
        print("\nSample / guide:")
        print(challenge["sample"])
        pause()


def quick_reviewer():
    heading("Quick Reviewer")
    for term, meaning in QUICK_NOTES:
        print(term.ljust(16), "-", meaning)
    pause()


# ------------------------------------------------------------
# PART 6 - MINI ACTIVITIES
# ------------------------------------------------------------

def activity_greeting():
    heading("Personal Introduction")
    name = input("Enter your name: ")
    course = input("Enter your course: ")
    print("\nHello,", name)
    print("Course:", course)
    print("Welcome to ITCS 102!")
    pause()


def activity_data_types():
    heading("Data Types")
    name = input("Name: ")
    age = ask_number("Age: ", 0)
    height = ask_float("Height in meters: ")
    is_student = ask_yes_no("Are you a student? (yes/no): ")
    print("\nYour information")
    print("Name:", name, "| Type:", type(name))
    print("Age:", age, "| Type:", type(age))
    print("Height:", height, "| Type:", type(height))
    print("Student:", is_student, "| Type:", type(is_student))
    pause()


def activity_calculator():
    heading("Simple Calculator")
    first = ask_float("First number: ")
    second = ask_float("Second number: ")
    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = ask_number("Operation: ", 1, 4)
    if choice == 1:
        answer = first + second
    elif choice == 2:
        answer = first - second
    elif choice == 3:
        answer = first * second
    else:
        if second == 0:
            print("Cannot divide by zero.")
            pause()
            return
        answer = first / second
    print("Answer:", answer)
    pause()


def activity_age_group():
    heading("Age Group")
    age = ask_number("Enter age: ", 0)
    if age <= 5:
        group = "INFANT"
    elif age <= 12:
        group = "KID"
    elif age <= 15:
        group = "PRE-TEEN"
    elif age <= 19:
        group = "TEENAGER"
    elif age <= 29:
        group = "EARLY ADULTHOOD"
    else:
        group = "ADULT"
    print("Age group:", group)
    pause()


def activity_banknotes():
    heading("Banknote Breakdown")
    amount = ask_number("Enter whole peso amount: ", 0)
    original = amount
    denominations = [1000, 500, 200, 100, 50, 20, 10, 5, 1]
    print("\nBreakdown for", original)
    for bill in denominations:
        count = amount // bill
        amount = amount % bill
        print(str(bill).rjust(5), "x", count)
    pause()


def activity_pattern():
    heading("Star Triangle")
    rows = ask_number("How many rows? ", 1, 30)
    for row in range(1, rows + 1):
        print("* " * row)
    pause()


def activity_factorial():
    heading("Factorial")
    number = ask_number("Enter a number from 0 to 12: ", 0, 12)
    answer = 1
    for value in range(1, number + 1):
        answer = answer * value
    print(number, "! =", answer)
    pause()


def activity_jeepney():
    """A small menu-based version of the repository jeepney simulator."""
    passengers = []
    seats = 6
    fare = 13
    total_fare = 0
    route = ["Lucena", "Tayabas", "Sariaya"]

    while True:
        heading("Jeepney Simulator")
        print("Route:", " -> ".join(route))
        print("Passengers:", passengers)
        print(len(passengers), "of", seats, "seats occupied")
        print("Fare per passenger:", fare)
        print_line()
        print("1. Sakay")
        print("2. Priority passenger")
        print("3. Para po - remove by name")
        print("4. Baba sa pinto")
        print("5. Seat check")
        print("6. Reverse route")
        print("7. Show total fare")
        print("8. Back")
        choice = ask_number("\nChoose: ", 1, 8)

        if choice == 1 or choice == 2:
            if len(passengers) >= seats:
                print("PUNO NA! No seats available.")
            else:
                name = input("Passenger name: ")
                passengers.append(name)
                total_fare += fare
                if choice == 1:
                    print(name, "boarded at the back.")
                else:
                    print(name, "took the priority seat.")
            pause()

        elif choice == 3:
            name = input("Who is getting off? ")
            if name in passengers:
                passengers.remove(name)
                print(name, "got off. Ingat po!")
            else:
                print(name, "is not on this jeep.")
            pause()

        elif choice == 4:
            if passengers:
                left = passengers.pop(0)
                print(left, "got off at the door.")
            else:
                print("The jeepney is empty.")
            pause()

        elif choice == 5:
            heading("Seat Check")
            if not passengers:
                print("No passengers.")
            for index, name in enumerate(passengers, start=1):
                print("Seat", index, ":", name)
            pause()

        elif choice == 6:
            route.reverse()
            print("New route:", route)
            pause()

        elif choice == 7:
            print("Total fares collected:", total_fare)
            pause()

        else:
            return


def activity_shipping():
    heading("Freight Calculator")
    sender = input("Sender name: ")
    item = input("Item type: ")
    weight = ask_float("Weight in kg: ")
    distance = ask_float("Distance in km: ")
    fragile = ask_yes_no("Is it fragile? (yes/no): ")
    international = ask_yes_no("International? (yes/no): ")
    express = ask_yes_no("Express? (yes/no): ")

    base_cost = (weight * 2.50) + distance
    shipping_rate = "Standard Shipping"
    total = base_cost

    if weight <= 2 and distance <= 100 and not express and not international:
        shipping_rate = "Free Shipping"
        total = 0
    elif international and express:
        shipping_rate = "International Express"
        total = (base_cost * 1.40) + 50
    elif express and weight > 20:
        shipping_rate = "Heavy Express"
        total = (base_cost * 1.20) + 25
    elif weight > 30 or distance > 100:
        shipping_rate = "Oversized"
        total = (base_cost * 1.20) + 30

    print("\n--- Shipping Receipt ---")
    print("Sender:", sender)
    print("Item:", item)
    print("Fragile:", fragile)
    print("Shipping:", shipping_rate)
    print("Total cost: P", round(total, 2))
    pause()


def activity_loan_check():
    heading("Sample Loan Eligibility")
    print("This is a classroom example, not a real loan decision.")
    age = ask_number("Age: ", 0)
    employed = ask_yes_no("Are you employed? (yes/no): ")
    credit = ask_number("Credit score: ", 0)
    income = ask_float("Annual income: ")

    if age < 21 or not employed:
        print("Baseline criteria failed.")
    elif credit >= 750:
        if income >= 100000:
            print("Sample interest rate: 4.5%")
        else:
            print("Sample interest rate: 5.0%")
    elif credit >= 600:
        collateral = ask_yes_no("Do you have collateral? (yes/no): ")
        if collateral:
            print("Sample interest rate: 7.0%")
        elif income >= 40000:
            print("Sample interest rate: 8.0%")
        else:
            print("Sample interest rate: 9.5%")
    else:
        print("Rejected: credit score too low.")
    pause()


    anime = {
        "Old Anime": {
            "Dragon Ball": {
                "Goku": ["Saiyan who loves to fight", "Kamehameha"],
                "Vegeta": ["Prince of the Saiyans", "Final Flash"],
                "Piccolo": ["Namekian warrior", "Special Beam Cannon"]
            },
            "Hunter x Hunter": {
                "Gon": ["Young Hunter searching for his father", "Jajanken"],
                "Killua": ["Heir of the Zoldyck family", "Godspeed"]
            },
            "Fullmetal Alchemist": {
                "Edward": ["The Fullmetal Alchemist", "Alchemy"]
            }
        },
        "New Anime": {
            "Jujutsu Kaisen": {
                "Yuji": ["Vessel of Sukuna", "Black Flash"],
                "Gojo": ["Strongest jujutsu sorcerer", "Limitless"]
            },
            "Frieren": {
                "Frieren": ["Elf mage on a long journey", "Zoltraak"]

            }
        }
    }

    while True:
        heading("Anime Character Database")
        print("1. Show all characters")
        print("2. Search character")
        print("3. Add character")
        print("4. Count characters")
        print("5. Back")
        choice = ask_number("\nChoose: ", 1, 5)

        if choice == 1:
            heading("Anime Library")
            for category, shows in anime.items():
                print("\n" + category)
                for title, characters in shows.items():
                    print("  " + title)
                    for name, info in characters.items():
                        print("    ", name, "-", info[0], "| Power:", info[1])
            pause()

        elif choice == 2:
            search = input("Character name: ").strip().lower()
            found = False
            for category, shows in anime.items():
                for title, characters in shows.items():
                    for name, info in characters.items():
                        if search == name.lower():
                            print(name, "is from", title, "(", category, ")")
                            print("Description:", info[0])
                            print("Power:", info[1])
                            found = True
            if not found:
                print("Character not found.")
            pause()

        elif choice == 3:
            print("Categories:")
            categories = list(anime.keys())
            for index, category in enumerate(categories, start=1):
                print(index, category)
            category_choice = ask_number("Category number: ", 1, len(categories))
            category = categories[category_choice - 1]
            title = input("Anime title: ").strip()
            name = input("Character name: ").strip()
            description = input("Description: ").strip()
            power = input("Power or skill: ").strip()
            if title not in anime[category]:
                anime[category][title] = {}
            anime[category][title][name] = [description, power]
            print("Character saved.")
            pause()

        elif choice == 4:
            total = 0
            for shows in anime.values():
                for characters in shows.values():
                    total += len(characters)
            print("Total characters:", total)
            pause()

        else:
            return


def mini_activities():
    activities = [
        ("Personal Introduction", activity_greeting),
        ("Data Types", activity_data_types),
        ("Simple Calculator", activity_calculator),
        ("Age Group", activity_age_group),
        ("Banknote Breakdown", activity_banknotes),
        ("Star Triangle", activity_pattern),
        ("Factorial", activity_factorial),
        ("Jeepney Simulator", activity_jeepney),
        ("Freight Calculator", activity_shipping),
        ("Loan Eligibility Example", activity_loan_check),
        ("Anime Character Database", activity_anime_database),
    ]

    while True:
        heading("Practice Activities")
        for index, item in enumerate(activities, start=1):
            print(str(index) + ". " + item[0])
        print(str(len(activities) + 1) + ". Back")
        choice = ask_number("\nChoose an activity: ", 1, len(activities) + 1)
        if choice == len(activities) + 1:
            return
        activities[choice - 1][1]()


# ------------------------------------------------------------
# PART 7 - QUIZ AND PROGRESS
# ------------------------------------------------------------

def take_quiz():
    questions = QUIZ_QUESTIONS[:]
    random.shuffle(questions)
    score = 0
    heading("ITCS 102 Practice Quiz")
    print("There are", len(questions), "questions.")
    pause()

    for number, question in enumerate(questions, start=1):
        heading("Question " + str(number))
        print(question["question"])
        print()
        for index, choice in enumerate(question["choices"], start=1):
            print(str(index) + ". " + choice)
        answer = ask_number("\nYour answer: ", 1, len(question["choices"]))
        if answer == question["answer"]:
            print("\nCorrect!")
            score += 1
        else:
            correct = question["choices"][question["answer"] - 1]
            print("\nNot quite. Correct answer:", correct)
        print(question["explain"])
        pause()

    heading("Quiz Result")
    print("Your score:", score, "out of", len(questions))
    percentage = score / len(questions) * 100
    print("Percentage:", round(percentage, 1), "%")
    if percentage >= 90:
        print("Excellent work!")
    elif percentage >= 75:
        print("Good job. Review the topics you missed.")
    elif percentage >= 50:
        print("Keep practicing. You are getting there.")
    else:
        print("Read the lessons again and try another quiz.")
    pause()


def random_question():
    question = random.choice(QUIZ_QUESTIONS)
    heading("Random Review Question")
    print(question["question"])
    for index, choice in enumerate(question["choices"], start=1):
        print(index, choice)
    answer = ask_number("\nYour answer: ", 1, len(question["choices"]))
    if answer == question["answer"]:
        print("Correct!")
    else:
        print("Correct answer:", question["choices"][question["answer"] - 1])
    print(question["explain"])
    pause()




# ------------------------------------------------------------
# EXTRA REFERENCE - ORIGINAL REVIEWER.PY BUSINESS LOAN EXAMPLE
# ------------------------------------------------------------

def activity_business_loan_reviewer():
    """A classroom rewrite of the separate reviewer.py example."""
    heading("Original Reviewer - Business Loan Assessment")
    print("This sample follows the conditions from reviewer.py.")
    print("It is only a programming exercise, not financial advice.")
    age = ask_number("Applicant age: ", 0)
    revenue = ask_float("Monthly revenue: ")
    credit = ask_number("Credit score: ", 0)
    years = ask_number("Years in business: ", 0)
    default_history = ask_yes_no("Any default history? (yes/no): ")
    collateral_name = input("Collateral name: ")
    collateral_value = ask_float("Collateral value: ")

    maximum_loan = 0
    base_fee = 0
    surcharge = 0

    if age >= 21 and years >= 2 and not default_history:
        print("\nBaseline passed.")
        if credit >= 720:
            maximum_loan = revenue * 3
            print("High credit tier.")
            if revenue >= 720:
                base_fee = maximum_loan * 0.015
            else:
                base_fee = maximum_loan * 0.025

            if collateral_value >= maximum_loan:
                print(collateral_name, "collateral accepted.")
            else:
                print("Collateral not accepted.")
            surcharge = maximum_loan * base_fee
            if collateral_value % 500 != 0:
                surcharge += 250

        elif credit > 620:
            maximum_loan = revenue * 1.5
            print("Middle credit tier.")
            if years >= 5:
                base_fee = maximum_loan * 0.02
            else:
                base_fee = maximum_loan * 0.035

            if collateral_value >= maximum_loan:
                print(collateral_name, "collateral accepted.")
            else:
                print("Collateral not accepted.")
            surcharge = maximum_loan * base_fee
            if collateral_value % 500 != 0:
                surcharge += 250
        else:
            print("Credit score too low.")
    else:
        print("Baseline failed.")

    print("\nAssessment summary")
    print("Maximum loan example:", round(maximum_loan, 2))
    print("Base fee value:", round(base_fee, 2))
    print("Surcharge example:", round(surcharge, 2))
    print("Note: The original reviewer.py has unusual fee calculations;")
    print("this page preserves the learning idea, not a real lending formula.")
    pause()


def activity_pattern_x():
    heading("X Pattern")
    rows = ask_number("Enter an odd number of rows: ", 3, 25)
    for row in range(rows):
        for column in range(rows):
            if row == column or row + column == rows - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()
    pause()


def activity_counting_triangle():
    heading("Mini Activity - Counting Triangle")
    rows = ask_number("Number of rows: ", 1, 20)
    counter = 1
    for row in range(1, rows + 1):
        for column in range(row):
            print(counter, end=" ")
            counter += 1
        print()
    pause()


def activity_diamond():
    heading("Diamond Pattern")
    rows = ask_number("Half-height of diamond: ", 1, 15)
    for row in range(1, rows + 1):
        spaces = rows - row
        stars = row
        print(" " * spaces + "* " * stars)
    for row in range(rows - 1, 0, -1):
        spaces = rows - row
        stars = row
        print(" " * spaces + "* " * stars)
    pause()


def activity_loan_payment_schedule():
    heading("Monthly Loan Schedule")
    amount = ask_float("Loan amount: ")
    years = ask_number("Loan period in years: ", 1, 30)
    rate = ask_float("Monthly interest rate as decimal (example 0.0025): ")
    months = years * 12
    principal = amount / months
    remaining = amount

    print("\nMonth | Payment | Interest | Principal | Remaining")
    print("-" * 62)
    for month in range(1, months + 1):
        interest = remaining * rate
        payment = principal + interest
        remaining = remaining - principal
        print(
            str(month).ljust(5), "|",
            str(round(payment, 2)).ljust(7), "|",
            str(round(interest, 2)).ljust(8), "|",
            str(round(principal, 2)).ljust(9), "|",
            round(max(remaining, 0), 2)
        )
    pause()


def activity_function_box():
    heading("Function and Box")
    size = ask_number("Enter box size: ", 2, 20)

    def draw_box(box_size):
        for row in range(box_size):
            for column in range(box_size):
                if row == 0 or row == box_size - 1:
                    print("* ", end="")
                elif column == 0 or column == box_size - 1:
                    print("* ", end="")
                else:
                    print("  ", end="")
            print()

    draw_box(size)
    pause()


def activity_string_escape_practice():
    heading("Escape Sequence Practice")
    print("New line: \\n")
    print("Tab: \\t")
    print("Backslash: \\\\")
    print('Quote: "')
    print("\nExample:")
    print("Student\\tCourse\\nAlex\\tBSIT")
    pause()


def activity_list_practice():
    heading("List Practice")
    values = []
    count = ask_number("How many items will you enter? ", 1, 15)
    for index in range(count):
        item = input("Item " + str(index + 1) + ": ")
        values.append(item)
    print("\nYour list:", values)
    print("Number of items:", len(values))
    if values:
        print("First item:", values[0])
        print("Last item:", values[-1])
    pause()


def activity_boolean_login():
    heading("Login Loop")
    saved_user = "Pogi"
    saved_password = "123"
    attempts = 0
    logged_in = False

    while not logged_in:
        username = input("Username: ")
        password = input("Password: ")
        attempts += 1

        if username == saved_user and password == saved_password:
            logged_in = True
            print("Login successful.")
        else:
            print("Incorrect username or password.")
            if attempts >= 3:
                print("Three attempts completed. You can still try again.")
    print("Login attempts:", attempts)
    pause()


def extended_practice():
    items = [
        ("Business Loan Reviewer", activity_business_loan_reviewer),
        ("X Pattern", activity_pattern_x),
        ("Counting Triangle", activity_counting_triangle),
        ("Diamond Pattern", activity_diamond),
        ("Loan Payment Schedule", activity_loan_payment_schedule),
        ("Function Box", activity_function_box),
        ("Escape Sequence Practice", activity_string_escape_practice),
        ("List Practice", activity_list_practice),
        ("Login Loop", activity_boolean_login),
    ]

    while True:
        heading("More Repository Activities")
        for index, item in enumerate(items, start=1):
            print(index, item[0])
        print(len(items) + 1, "Back")
        choice = ask_number("Choose: ", 1, len(items) + 1)
        if choice == len(items) + 1:
            return
        items[choice - 1][1]()



# ------------------------------------------------------------
# PART 8 - PROGRAM INFORMATION AND MAIN MENU
# ------------------------------------------------------------

def about_program():
    heading("About This Project")
    print("Course: ITCS 102 - Fundamentals of Computer Programming")
    print("Purpose: Review basic Python lessons, activities and code challenges.")
    print("Purpose: In compliance in final project for the subject of ITCS101")
    print("Author: Philip A. Laureta Jr.")
    print()
    print("Repository materials represented in this reviewer:")
    print("- Activities 1 - 25")
    print("- Code Challenges 1 - 9")
    print("- The original reviewer.py loan assessment example")
    print("- The supplied Python Lessons interactive menu")
    print("- The built-in Repository Activity Index lists every source file.")
    print()
    print("The reviewer explains the intended beginner concept and uses safer examples.")
    print()
    print("This is a learning aid. Run the examples, change values and practice.")
    pause()


def main_menu():
    while True:
        heading(APP_NAME)
        print("A simple study companion for Mr. Venn Marc Gumial;")
        print_line()
        print("1. Lessons")
        print("2. Reviewer")
        print("3. Code Challenge Guide")
        print("4. Activities")
        print("5. More Repository Activities")
        print("6. Quizzes")
        print("7. Random Review Question")
        print("8. About This Program")
        print("9. Repository Activity Index")
        print("10. Exit")
        print_line()
        choice = ask_number("Select an option: ", 1, 10)

        if choice == 1:
            browse_lessons()
        elif choice == 2:
            quick_reviewer()
        elif choice == 3:
            browse_challenges()
        elif choice == 4:
            mini_activities()
        elif choice == 5:
            extended_practice()
        elif choice == 6:
            take_quiz()
        elif choice == 7:
            random_question()
        elif choice == 8:
            about_program()
        elif choice == 9:
            show_repository_map()
        else:
            heading("Thank You")
            slow_message("Thank you for studying with the ITCS 102 Reviewer!")
            print("Keep practicing Python. Small steps make progress.")
            break




# ------------------------------------------------------------
# REPOSITORY CONTENT CHECKLIST
# This list helps students find the matching original source.
# ------------------------------------------------------------

REPOSITORY_MAP = {
    "activity1.txt": "Printing name and program",
    "activity2.py": "Hello World",
    "activity3.py": "Python Variables",
    "activity4.py": "Escape sequence",
    "activity5.py": "Dynamic input",
    "activity6.py": "input, type and conversion",
    "activity7.py": "Arithmetic and assignment operators",
    "activity8.py": "String concatenation and hobbies",
    "activity9.py": "Relational operators",
    "activity10.py": "If, else, and, or login conditions",
    "activity11.py": "get.pass password input",
    "activity12.py": "Age group conditions",
    "activity13.py": "Nested loan conditions",
    "activity14.py": "For loop counting backward",
    "activity15.py": "Nested for loop",
    "activity16.py": "Star triangle",
    "activity17.py": "Lists and slicing",
    "activity18.py": "Boolean and while loop",
    "activity19.py": "Login attempts",
    "activity20.py": "Collecting anime titles",
    "activity21.py": "Jeepney simulator",
    "activity22.py": "Anime power ranking dictionaries",
    "activity23.py": "Factorial, greeting and box functions",
    "activity24.py": "Importing functions from another file",
    "activity25.py": "Nested anime database with search and add",
    "codechallenge1.py": "House made from printed characters",
    "codechallenge2.py": "Banknote breakdown",
    "codechallenge3.py": "Global freight calculator",
    "codechallenge4.py": "Bank loan and interest approver",
    "codechallenge5.py": "Star and number patterns",
    "codechallenge6.py": "X pattern",
    "codechallenge7.py": "Counting triangle",
    "code_challenge8.py": "Diamond pattern",
    "codechallenge9.py": "Loan schedule and pattern tasks",
    "reviewer.py": "Business loan assessment using nested conditions",
}


def show_repository_map():
    heading("Repository Activity Index")
    for filename, topic in REPOSITORY_MAP.items():
        print(filename.ljust(22), "-", topic)
    pause()



# ------------------------------------------------------------
# PART 9 - START PROGRAM
# ------------------------------------------------------------

if __name__ == "__main__":
    loading()
    main_menu()
    