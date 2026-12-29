# Expense Tracker Project
expensesList=[]   #list of expenses in form of Dictionary
print(" welcome to expenses tracker: khoob kmao, khoob udao")
while True:
    print("====menu====")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Khrcha")
    print("4. Exit")
    
    choice=int(input("Please enter your choice: "))
    
# 1. Add Expenses    
    if(choice== 1):
        date=input("On which date did you spend the money?: ")
        category=input("What type of expense was it?(Food, Travle, Makeup, Books): ")
        description=input("please provide more details: ")
        amount=float(input("enter the ammount: "))
        
        expenses={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount 
        }
        
        expensesList.append(expenses)
        print("expenses is added succesfully")
        
    
# 2. View All Expenses
    elif(choice== 2):
        if( len(expensesList)==0 ):
            print("No expenses added, jao phle kharcha kro. ")
            
        else:    
            print("===== ye h aapka saara expenses =====")
            count= 1
            for eachkharcha in expensesList:
                print(f"Kharcha Number {count} -> {eachkharcha['date']}, {eachkharcha['category']}, {eachkharcha['description']}, {eachkharcha['amount']} ")
                count= count+1
         
# 3. View Total Khrcha
    elif(choice== 3):
        total= 0
        for eachkhrcha in expensesList:
            total= total+ eachkhrcha["amount"]
            
        print("\n Total khrcha= ", total)   
        
# 4. Exit
    elif(choice== 4):
        print("thnku")
        break
    else:
        print("Invalid Choice,Try again")   
        
        
        
         
                