
#This will ask the suser for their number and add one to it so that the while loop will work properly.
usernumber = float(input("Enter a positive number: ")) + 1
#This will store the original number so that it can be used in the final print statement.
originalnumber = usernumber - 1
#This will initialize the sum variable to 0
sum = 0
#This will check if the user input is a negative number and ask for a positive number until a valid input is given.
while usernumber < 0:
    print("Invalid input. Please enter a positive number.")
    #This will ask the user for a positive number until a valid input is given.
    usernumber = float(input("Enter a positive number: "))
#When the user input is valid, this will run
while usernumber > 0:
    #This will subtract 1 from the user input and add it to the sum variable until the user input is 0.
    usernumber = usernumber - 1;
    #This will add the user input to the sum variable.
    sum += usernumber
    #When the user input is 0, this will run
while usernumber == 0:
    #This will print the sum of the first n positive integers.
    print("The sum of the first", int(originalnumber), "positive integers is:", sum)
    #This will break the loop and end the program.
    break
