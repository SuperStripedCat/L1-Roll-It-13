want_instruction =input('Do you want to see the instruction').lower()

# check the user say yes /no
if want_instruction  == "yes": or want_instruction =="y":
    print("you said yes")
elif want_instruction == "no" or want_instruction == "n":
    print("you said no")
else:
    print("please enter yes / no")



