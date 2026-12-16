import random

print("WELCOME TO NUMBER GUESSING GAME!")
print("GUESS A NUMBER BETWEEN 1 AND 50")
print("YOU HAVE ONLY 5 ATTEMPTS!")

secret = random.randint(1 , 50)

attempts = 0
max_attempts = 5

won = False

while attempts <= 5 :

     number = int(input("enter your guessed number : "))
     print("attempts : ",(attempts + 1))
     attempts = attempts + 1
     if number == secret :
          print("YOU WON THE GAME!")
          print("YOU GUESSED IT IN ",attempts,"ATTEMPTS")
          won = True
          break
     else:
          difference = abs(number - secret)
          if difference <= 3 :
               print("HOT,You are very close")
          elif difference <= 10 :
               print("WARM,getting closer ")
          elif difference <= 15 :
               print("COLD,you are not close to number")
          else:
               print("ICE COLD , YOU ARE NOWHERE WINNING THIS GAME! ")
          remaining = max_attempts - attempts
          print("remaing lives are : ",end = " ")

          for i in range (remaining) :
               print("❤️",end = " ")
          print()

if not won :
     print("GAME OVER , YOU RAN OUT OF ATTEMPTS!")
     print("the secret number is :",secret)

     
     

     


