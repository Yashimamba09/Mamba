def get_intro():
    opening = input(""" Select number: 
   1.Fibonacci Sequence
   2.Prime Number Check
   3. Prime Number Range 
   4.Multiplication Table
   5.Factorial
   6. Collatz Sequence
""")
    return opening




def get_fibonacci(intros): 
   value = 1
   values = 1 

   while True: 
    print(value)
    value = values 
    add_value = value+values
    values = add_value

intros = get_intro()
    

if intros == "1":
 user_input = input("Select value: ")
 print(user_input)

if user_input == user_input:
   break
get_fibonacci(intros)


if intros == "2":
   prime = input(" Enter a number to check if it is a prime:  ")

elif intros == "3":
   print(" Enter prime number")

else:
   print("Whoops that is not listed!")
   print("Select a number listed between 1-6, and try again. ")