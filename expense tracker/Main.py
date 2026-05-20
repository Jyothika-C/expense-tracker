import json
class ExpenseTracker:
    def add_expense(self):
        try:
            with open("expenses.json", "r") as f:
                expenses = json.load(f)   
        except FileNotFoundError:
            expenses = []              
        while True:
            amount=int(input("Enter the amount spent"))
            category=input("Enter category")
            note=input("Enter additional information")
            date=input("Enter date on which it is spent")
            expenses.append({
            "Amount": amount,
            "Category": category,
            "Note":note,
            "Date":date
            })
            choice=input("Enter y/n to add another expense")
            if choice=='n':
                break
        with open("expenses.json", "w") as f:
            json.dump(expenses, f, indent=4)
    def view_expenses(self):
        with open("expenses.json","r")as f:
            data=json.load(f)
        print("{:<10}{:<15}{:<15}{:<15}".format("Amount","Category","Note","Date"))
        for i in data:
               print("{:<10}{:<15}{:<15}{:<15}".format(
               i["Amount"],
               i["Category"],
               i["Note"],
               i["Date"]
         ))
    def view_category(self):
          choice=input("Enter Category or date in which u want to view data")
          with open("expenses.json","r")as f:
            data=json.load(f)
          if choice=="category":
              category=input("enter the category")
              print("{:<10}{:<15}{:<15}{:<15}".format("Amount","Category","Note","Date"))
              for i in data:
                  if i["Category"].lower()==category.lower():
                      print("{:<10}{:<15}{:<15}{:<15}".format(
                       i["Amount"],
                       i["Category"],
                       i["Note"],
                       i["Date"]
               ))
          else :
              date=input("enter the date")
              print("{:<10}{:<15}{:<15}{:<15}".format("Amount","Category","Note","Date"))
              for i in data:
                  if i["Date"]==date:
                      print("{:<10}{:<15}{:<15}{:<15}".format(
                       i["Amount"],
                       i["Category"],
                       i["Note"],
                       i["Date"]
               ))
    def total_expenses(self):
        sum=0
        with open("expenses.json","r")as f:
            data=json.load(f)
        for i in data:
                sum+=i["Amount"]
        return sum
    def remove_expenses(self):
        category=input("Enter category to remove: ")
        with open("expenses.json","r") as f:
            data=json.load(f)
        new_data=[]
        for i in data:
            if i["Category"].lower() != category.lower():
                new_data.append(i)
        with open("expenses.json","w") as f:
            json.dump(new_data,f)
        print("Expenses removed")

choice=0
obj=None
while True:
    print("=============Expense tracker==========")
    print("1.Add Expense\n2.View Expense\n3.Total Spending\n4.Filter By Category\n5.Delete Expenses\n6.Save & Exit")
    choice=int(input("Enter your choice"))
    obj=ExpenseTracker()
    if choice==1:
        obj.add_expense()
    elif choice==2:
        obj.view_expenses()
    elif choice==3:
        print(obj.total_expenses())
    elif choice==4:
        obj.view_category()
    elif choice==5:
        obj.remove_expenses()
    else:
        break



