[c_01_yes_no.py](https://github.com/user-attachments/files/25589510/c_01_yes_no.py)
want_instruction =input("Do you want to see the instruction? "). lower()

while True:
# check the user says yes / no
if want_instruction  == "yes": or want_instruction == "y":^
    print("you said yes")
elif want_instruction == "no" or want_instruction == "n":
    print("you said no")
else:
    print("please enter yes / no")

print("we done")
