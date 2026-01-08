import random as rd
Correct_Ans=rd.randint(0,10)
count=0
while True:
    count+=1
    n=int(input("Guess a number[0-10]:"))
    if(n==Correct_Ans):
        print("Guessed it right.")
        break
    if(n>Correct_Ans):
        print("Too high")
    else:
        print("Too low")

print("Number of attempts:",count)






