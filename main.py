from datetime import datetime

def add_task(task_list):
   task_text=input("What needs to be done?")

   if task_text.strip():
      current_date=datetime.now().strftime("%d-%m-%Y %H:%M")

      new_item={
         "task":task_text,
         "Status":"Pending",
         "date":current_date
      }

      task_list.append(new_item)
      print(f"Added on {current_date}")
      print("="*30)
   else:
      print("Task cannot be empty")
   return task_list


def view_task(tasks_list):
   if not tasks_list:
      print("Nothing to display")
   else:
      for i, t in enumerate(tasks_list,1):
         print(f"{i}.{t['task']} | {t['date']}  | {t['Status']}")
   print("="*30)      

def delete_task(tasks_list):
   if not tasks_list:
      print("Nothing to delete")
   else:
      number=input("Which number of task do you want to delete?")
      num=int(number)
      tasks_list.pop(num-1)
   return tasks_list



def add_expense(expense_list):
   item=input("What did you buy? ")
   amount_str=input("How much did it cost? ")
   try:
      amount=float(amount_str)
      new_expenses={
         "item":item,
         "amount":amount,
         "date":datetime.now().strftime("%d-%m-%Y")
      }
      expense_list.append(new_expenses)
      print(f"Saved :{amount} for {item}")
   except:
      print("Please enter valid value")

   return expense_list


def view_expense(expense_list):
   if not expense_list:
      print("No expense recorded yet")
   else:
      total=0

      for i,exp in enumerate(expense_list,1):
         print(f"{i}. {exp['item']} : RS.{exp['amount']}")

         total=total+exp['amount']

      print("The total is ",total)
   


def main():
    tasks=[]
    expenses=[]
    name=input("Enter your name")
    print(f"Welcome, {name} 🙏")

    while True:
     
     print("\n[1] ➕ Add Task")
     print("[2] 👀 View Task")
     print("[3] 👀 Delete Task")
     print("[4] 💵 Budget Tracker")
     print("[] ❌ Exit")

     choice=input("Select an option from 1-4")

     match choice:
        case "1":
           tasks=add_task(tasks)
        case "2":
           view_task(tasks)
        case "3":
           tasks=delete_task(tasks)
        case "4":
           print("1. Add expense")
           print("2. View Expense")
           sub_choice=input("Select a option")
           match sub_choice:
              case "1":
                 expenses=add_expense(expenses)
              case "2":
                 view_expense(expenses)
        case "5":
           print("Exiting, Have a productive day👋")
           break
        case _:
           print("Please enter valid information")


if __name__ == "__main__":
    main()


