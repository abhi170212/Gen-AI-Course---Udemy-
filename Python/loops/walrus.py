# Python 3.7 or below
user_input = input("Enter your name: ")
if user_input != "":
    print(f"Hello, {user_input}!")



if (user_input := input("Enter your name: ")) != "":
    print(f"Hello, {user_input}!")
    ## upar wala hai wo ek walrus ka use kiya hai 
    ## walrus se hum assign aur use ek hi line me kr lete hai.
##############################################################################################

line = input("Enter a line (empty to quit): ")
while line != "":
    print("You typed:", line)
    line = input("Enter a line (empty to quit): ")


while (line := input("Enter a line (empty to quit): ")) != "":
    print("You typed:", line)


################################################################################################
                              ## walrus ka use krne wala hai ab 

          # list ko iterate krne me
numbers = [1, 2, 3, 4, 5, 6]
if (n := len(numbers)) > 3:
    print(f"List is long, it has {n} elements")
          #reading from lsit 
numbers = []

while (num := int(input("Enter a number (negative to quit): "))) >= 0:
    numbers.append(num)

print("Numbers entered:", numbers)
