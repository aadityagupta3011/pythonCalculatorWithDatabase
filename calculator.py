import time
import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

TABLE_NAME = "calculator_history"

def log_to_supabase(op1,op2,operation,result):
  url = f"{SUPABASE_URL}/rest/v1/{TABLE_NAME}"
  headers = {
    "apikey":SUPABASE_KEY,
    "Authorization":f"Bearer {SUPABASE_KEY}",
    "Content-Type":"application/json",
    "Prefer":"return=minimal"
  }
  data = {
    "operand1":op1,
    "operand2":op2,
    "operation":operation,
    "result":result
  }
  r = requests.post(url , headers=headers,json=data)
  if r.status_code not in (200,201):
    print("Failed to log to Supabase:",r.text)

def show_history():
    url = f"{SUPABASE_URL}/rest/v1/{TABLE_NAME}?select=*"
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
    }
    r = requests.get(url, headers=headers)
    if r.status_code == 200:
        data = r.json()
        if not data:
            print("No history found.")
        else:
            print("\n=== Calculator History ===")
            for row in data:
                print(f"{row['operand1']} {row['operation']} {row['operand2']} = {row['result']}")
            print("==========================\n")
    else:
        print("Failed to fetch history:", r.text)


a = float(input("Enter first number : "))
while True:
  print('''
Enter 
 + for Addition
 - for Subtraction
 * for Multiplication
 / for Division
 h for History
 q for quit
''')
  choose = input("Enter choice : ")
  total = 0
  match choose :
    case'+':
      b = float(input("Enter another number : " ))
      total = a+b
      print("The Addition of " , a ," and ", b ," is : ",total)
      log_to_supabase(a, b, '+', total)
    case'-':
      b = float(input("Enter another number : " ))
      total = a-b
      print("The Subtraction of " , a ," and ", b ," is : ",total)
      log_to_supabase(a, b, '-', total)
    case'*':
      b = float(input("Enter another number : " ))
      total = a*b
      print("The Multiplication of " , a ," and ", b ," is : ",total)
      log_to_supabase(a, b, '*', total)
    case'/':
      b = float(input("Enter another number : " ))
      if b != 0:
        total = a/b
        print("The Division of " , a ," and ", b ," is : ",total)
        log_to_supabase(a, b, '/', total)
      else:
        print("Cannot divide by zero..")
        continue
    case'q':
      print("Exiting...")
      break
    case 'h':
      show_history()
    case _:
      print("Kindly choose from the choices given above....")
      time.sleep(2)
      continue
      
  while True:
    isContinue = input("Do you want to Quit 'y' for yes and 'n' for no : ")
    if isContinue == 'y':
      print("Exiting...")
      quit()
    elif isContinue == 'n':
      break
    else:
      print("Enter valid choice...")
  a = total
