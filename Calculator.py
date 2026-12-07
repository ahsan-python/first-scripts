def Calculation():
  while True: 
    print("""You opened a sum calculator""")
    try: 
        num1 = float(input("Enter your first number:"))
        num2 = float(input("Enter your second number:"))
    except ValueError:
        print("You shoud enter a digit.")
        continue
        
    result = round(num1 + num2 , 2)    
    print(f"The sum of {num1} and {num2} is {result}")
    break

Calculation()
