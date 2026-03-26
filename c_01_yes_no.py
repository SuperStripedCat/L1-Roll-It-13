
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



# Main routine

# Ask the user if they want to see the instructions (check they say yes / no)
want_instructions = yes_no("Do you want to see the instruction? ")

# Display the instructions if requested...
if want_instructions == "yes":
    instructions()

print()
print("program continues")