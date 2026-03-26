
# function go here

def yes_no(question):

    """check user response to a question is yes / no (y/n), returns 'yes' or 'no'  """

    while True:

        response = input(question).lower()

        # check the user say yes / no / y / n
        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
           return "no"
        else:
            print("please enter yes / no")


def instructions():
    """prints instruction"""

    print("""
*** Instruction ***

Roll the dice and try to win!
""")

def int_checker():
    """checks users enter an integer more then / equal to 13"""

    error = "please enter an integer more than / equal to 13."

    while True:
        try:
            response = int(input("what is the game goal? "))

            if response < 13:
                print(error)
            else:
                return response

        except ValueError:
            print(error)


# Main routine

# Ask the user if they want to see the instructions (check they say yes / no)
want_instructions = yes_no("Do you want to see the instruction? ")

# Display the instructions if requested...
if want_instructions == "yes":
    instructions()

print()
game_goal = int_checker()
print(game_goal)