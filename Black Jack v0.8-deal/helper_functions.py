from cheat import CheatCard

def inputValidation(choices):
    while True:
        try:
            choice = int(input("Select an Option: "))
            if choice in choices:
                return choice
        except ValueError:
           print("Invalid Value")

def determineChoiceSpeed(size):
    if size >= 20:
        return 5
    if size >= 10:
        return 2.5
    return 1

def getName(value):
    if isinstance(value, CheatCard):
        return value.name
    return "No Card"