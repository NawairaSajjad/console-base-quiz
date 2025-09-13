print("\t\tRegister your self before attempting quiz")

userName = input("Enter your name : ")
emailAddress = input('enter email address : ')
setPassword = input('enter password : ')
verifyPassword = input(' confirm password : ')

if verifyPassword == setPassword :
    print("\nRegister Successfully!\n")
else:
    print("password didn't match")
    
print("Login your account\n")
loginByEmail = input("enter email address : ")
loginByPassword = input("enter password : ") 

if loginByEmail == emailAddress and loginByPassword == setPassword :
    print("\nLogin Successfully!!")
else :
    print("incorrect email or password")

print('Quiz Started')

while True :
    question = input('Q1. Which collection always maintains the order of elements in Python (3.7+)?\nA) Set\nB) Dictionary\nC)List\nD) None \n\t')
    if question == 'C' or question == 'c' :
        print('correct answer')
        break
    else:
        print("wrong answer, try again")

while True :
    question = input("Which of the following is TRUE? \nA) Tuples are immutable, lists are mutable \nB) Dictionaries allow duplicate keys \nC) Sets allow duplicate elements\nD) Lists are unordered\n\t")
    if question == 'A' or question == 'a' :
        print('correct answer')
        break
    else:
        print("wrong answer, try again")