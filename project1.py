#Personal Expense Tracker
from colorama import Fore,Style,init
init(autoreset=True)
Expenses=[]
while True:
  #Main menu display
  print(Fore.CYAN+"="*60)
  print("PERSONAL EXPENSE TRACKER".center(58))
  print(Fore.CYAN+"="*60)
  print("Select your choice from the following:")
  print(Fore.YELLOW+"1.Add new expense")
  print(Fore.YELLOW+"2.View all expenses")
  print(Fore.YELLOW+"3.category summary")
  print(Fore.YELLOW+"4.Get/Check budget")
  print(Fore.YELLOW+"5.Sarch expenses")
  print(Fore.YELLOW+"6.Exit")
  print(Fore.CYAN+"="*60)
  #asking for choice from user
  choice=int(input("enter  your choice :"))
  print("\n")
  #conditional statements for executing main menu.
  if choice==1:
       #Adding new expenses if choice is 1.
       print(Style.BRIGHT+"ADD EXPENSES")
       print("----ADD NEW EXPENSE----")
       print("Available categories:Food,Transport,Entertainment,Shopping,Bills,Others")
       category=input(Fore.YELLOW+"Enter the category:")
       amount=float(input(Fore.YELLOW+"Enter the amount:"))
       description=input(Fore.YELLOW+"Enter the desc:")
       Expense={}
       Expense["category"]=category.title()
       Expense["amount"]=amount
       Expense["desc"]=description.title()
       Expenses.append(Expense)
       print(Fore.GREEN+"Expense added successfully!")
       print(Expenses)
  elif choice==2: 
    #View expenses 
    print(Style.BRIGHT+"VIEW EXPENSES") 
    print("----ALL EXPENSES----")
    count=1
    total=0
    for i in Expenses:
        
        print(Fore.YELLOW+f"{count}.  | {i['category']}   | {i['amount']} |   {i['desc']}")
        total=total+i['amount']
        count+=1
    print("-"*60)
    #printing total expenses
    print(f"Total expenses:{total}")
    print("\n")
  elif choice==3:
     #Summary of expenses
     print("\n")
     print(Style.BRIGHT+"VIEW SUMMARY")
     print("----CATEGORY SUMMARY----")
     category_summary={}
     for i in Expenses:
        category=i["category"]
        amount=i["amount"]
        if category in category_summary:
           category_summary[category]+=amount
        else:
           category_summary[category]=amount
     total=0
     for category,amount in category_summary.items():
        print(Fore.YELLOW+f"{category} : {amount}")

        total=total+amount

     print("-"*40)
     #printing total expenses as per category.
     print(Fore.YELLOW+"Total:",total)
     print("\n")
  elif choice==4:
     #Declaring budget and checking against total expenses.
     budget=5000
     print(Style.BRIGHT+"BUDGET CHECKER")
     print("----BUDGET STATUS----")
     print("My Current budget is :",budget)
     print("My expenses till now :",total)
     if total>budget:
        print(Fore.RED+"Hey you are out of budget!")
     else:
      print("Remaining budget :",budget-total)
      print(Fore.GREEN+"Your are within budget!Keep it up")
  elif choice==5:
     #search option to search category-wise,amount-wise,description-wise as per your wish.
     print(Style.BRIGHT+"SEARCH")
     see=input("What to search :")
     for i in Expenses:
      if i["category"]==see.title():
        print(Fore.YELLOW+f"{i["category"]} | {i["amount"]}  | {i["desc"]}")
      elif i["amount"]==float(see):
        print(Fore.YELLOW+f"{i["category"]} | {i["amount"]}  | {i["desc"]}")
      elif i["desc"]==see.title():
        print(Fore.YELLOW+f"{i["category"]} | {i["amount"]}  | {i["desc"]}")
      else:
        print("Sorry not found relatable")

  elif choice==6:
     #choice to exit through tracker.
     print(Style.BRIGHT+"Exit")
     print(Fore.YELLOW+"Have a great day!")
     break



