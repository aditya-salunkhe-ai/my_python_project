#KON BANEGA CROREPATI GAME
from colorama import Fore,Back,Style,init
init(autoreset=True)
import time
import random
friend=["yash","sunny","nilesh"]
#Main Game
print(Fore.CYAN+"="*60)
print(Fore.WHITE+"LET'S PLAY KON BANEGA CROREPATI".center(58))
print(Fore.CYAN+"="*60)
print(Fore.CYAN+"-"*60)
time.sleep(2)
#Welcoming the player
print(Fore.WHITE+"Welcome to the game")
play=input("What is your name:")
time.sleep(2)
print(Fore.WHITE+"Welcome",play,"let's play KON BANEGA CROREPATI")
print(Fore.CYAN+"-"*60)
time.sleep(2)
#Explaining the rules
print(Fore.WHITE+"Here are the rules of the game:")
time.sleep(3)
print(Fore.WHITE+"1.There are total 10 questions in the game")
time.sleep(3)
print(Fore.WHITE+"2.Every question have 4 options A,B,C,D")
time.sleep(3)
print(Fore.WHITE+"3.For every correct answer you will win some amount")
time.sleep(3)
print(Fore.WHITE+"4.If you give wrong answer the game will be over")
time.sleep(3)
print(Fore.WHITE+"YOU HAVE THREE LIFE LINES: 1)50-50\n                           2)Phone e_friend\n                           3)audience poll")
time.sleep(4)
#Starting the questions
print(Fore.CYAN+"\n\nYe raha sawal apke computer screen par")
#Questions
ques=["What is the capital of india?\nA)delhi  B)mumbai\nC)cheenai  D)kolkata","how many colors are in indian flag?\nA)4  B)5   \nC)3  D)7","what is the square root of 81?\nA)7  B)2  \nC)3  D)9",
"What is the capital of maharashtra?\nA)pune  B)nagpur\nC)mumbai  D)nashik","What is the capital of goa?\nA)panaji  B)mumbai\nC)pune  D)nagpur","What is the capital of rajasthan?\nA)jaipur  B)udaipur\nC)jodhpur  D)ajmer","What is the capital of kerala?\nA)trivandrum  B)cochin\nC)kollam  D)alappuzha","What is the capital of tamil nadu?\nA)mumbai  B)chennai\nC)pune  D)nagpur","What is the capital of karnataka?\nA)mumbai  B)bengaluru\nC)pune  D)nagpur","What is the capital of punjab?\nA)mumbai  B)chandigarh\nC)pune  D)nagpur"]

#Answers and values
ans=["A","C","D","C","A","A","A","B","B","B"]
values=[1000,2000,3000,5000,10000,20000,40000,80000,160000,320000]
life_line=["50-50","phone e_friend","audience poll"]
used_life=[]
#Total amount won
total=0
count=1
#Game loop
for i in range(len(ques)):
   print(Fore.YELLOW+f"Q{count}:{ques[i]}")
   count+=1
   print(Fore.YELLOW+"-"*60)
   time.sleep(5)
   print("Do you want to use any lifeline")
   player=input("Yes/No:")
   print(player)
   #Using life line
   if player.upper()=="YES":
        for j in life_line:
            print(j)
        #Asking which life line to use
        ask=input("Which life line do you want to use:")
        
        if ask.upper() in used_life:
               #If life line already used
               print("you have already used this life line")
               time.sleep(3)
               print("you should now go with a option or chose diff life line")
               q=input("so now what to lock:")
               #Checking answer
               if q.upper()==ans[i]:
                print(Fore.GREEN+"correct")
                print(Fore.GREEN+"you won:",values[i])
                time.sleep(1)
                print("You are playing very well keep it up!")
                total=values[i]
               #If wrong answer
               else:
                 print(Fore.RED+"wrong answer")
                 print(Fore.WHITE+"you won:",total)
                 print("You played very well thanks for playing best wishes for your life")
                 break
        else:
          #Using life line
          if ask.upper()=="50-50":
            
            #50-50 life line
            used_life.append(ask.upper())
            opt=["A","B","C","D"]
            correct=[ans[i]]
            #Removing two wrong options
            for el in opt:
               if el!=ans[i]:
                correct.append(el)
                break
           
            #Showing options after 50-50 
            print(f"this are your options now:{random.sample(correct,2)}")
            a=input("enter the option:")
            #Checking answer
            if a.upper()==ans[i]:
              print(Fore.GREEN+"correct")
              print(Fore.GREEN+"you won:",values[i])
              time.sleep(1)
              print("You are playing very well keep it up!")
              total=total+values[i]
            #If wrong answer
            else:
              print(Fore.RED+"wrong answer")
              print(Fore.WHITE+"you won:",total)
              print("You played very well thanks for playing best wishes for your life")
              break
          #phone e_friend life line      
          elif ask.lower()=="phone e_friend":
           used_life.append(ask.upper())
           #Calling a friend
           for o in friend:
              print(o)
           #Asking whom to call
           b=input("whom you want to call:")
           #Calling the selected friend
           if b.lower()=="yash":
              print("ok computer please call yash")
              time.sleep(4)
              print("so now you can ask question to your friend")
              time.sleep(7)
              #Getting friend's suggestion
              c=random.choice(["A","B","C","D"])
              print("Your friend said:",c)
              time.sleep(3)
              #Asking for final answer
              d=input("which option to chose now :")
              #Checking answer
              if d.upper()==ans[i]:
                 print(Fore.GREEN+"correct")
                 print(Fore.GREEN+"you won:",values[i])
                 time.sleep(1)
                 print(Fore.WHITE+"You are playing very well keep it up!")
                 total=total+values[i]
              #If wrong answer
              else:
                 print(Fore.RED+"wrong answer")
                 print(Fore.WHITE+"you won:",total)
                 print("You played very well thanks for playing best wishes for your life")
                 break
           elif b.lower()=="sunny":
              print("ok computer please call sunny")
              time.sleep(4)
              print("so now you can ask question to your friend")
              time.sleep(7)
              #Getting friend's suggestion
              c=random.choice(["A","B","C","D"])
              print("Your friend said:",c)
              time.sleep(3)
              #Asking for final answer
              d=input("which option to chose now :")
              if d.upper()==ans[i]:
                 print(Fore.GREEN+"correct")
                 print(Fore.GREEN+"you won:",values[i])
                 time.sleep(1)
                 print(Fore.WHITE+"You are playing very well keep it up!")
                 total=total+values[i]
        
              else:
                 print(Fore.RED+"wrong answer")
                 print(Fore.WHITE+"you won:",total)
                 print(Fore.WHITE+"You played very well thanks for playing best wishes for your life")
                 break
           elif b.lower()=="nilesh":
              print("ok computer please call nilesh")
              time.sleep(4)
              print("so now you can ask question to your friend")
              time.sleep(7)
              #Getting friend's suggestion
              c=random.choice(["A","B","C","D"])
              print("Your friend said:",c)
              time.sleep(3)
              #Asking for final answer
              d=input("which option to chose now :")
              if d.upper()==ans[i]:
                 print(Fore.GREEN+"correct")
                 print(Fore.GREEN+"you won:",values[i])
                 time.sleep(1)
                 print(Fore.WHITE+"You are playing very well keep it up!")
                 total=total+values[i]
        
              else:
                 print(Fore.RED+"wrong answer")
                 print(Fore.WHITE+"you won:",total)
                 print("You played very well thanks for playing best wishes for your life")
                 break
          #audience poll life line
          elif ask.lower()=="audience poll":
           print(f"NOw as per audience \n{ans[i]}:80%")
           used_life.append(ask.upper())
           e=input("enter whats your option:")
           #Checking answer
           if e.upper()==ans[i]:
              print(Fore.GREEN+"correct")
              print(Fore.GREEN+"you won:",values[i])
              time.sleep(1)
              print(Fore.WHITE+"You are playing very well keep it up!")
              total=total+values[i]
           #If wrong answer
           else:
                 print(Fore.RED+"wrong answer")
                 print(Fore.WHITE+"you won:",total)
                 print("You played very well thanks for playing best wishes for your life")
                 break
              
              
              
   #If no life line used       
   else:

     user=input("Enter your answer:")
     #Checking answer
     if user.upper()==ans[i]:
        print(Fore.GREEN+"correct")
        print(Fore.GREEN+"you won:",values[i])
        time.sleep(1)
        print("You are playing very well keep it up!")
        total=total+values[i]
     #If wrong answer
     else:
        print(Fore.RED+"wrong answer")
        print(Fore.WHITE+"you won:",total)
        print("You played very well thanks for playing best wishes for your life")
        break







      

        
           



          
            
               
               
               
               
               
               
                







 






    





