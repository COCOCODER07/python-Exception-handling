# Using a try and except
try:
    number = int(input("Enter your age:"))
    print("the number entered is", number)

# Using value error
except ValueError as ex:
    print("Exception:", ex)
print("This is the end of the programme")

# Multiple exceptions
try:
  num1, num2 = eval(input("Enter two numbers seperated by a comma:"))
  result = num1 / num2
  print("The result is", result)
except ZeroDivisionError as zde:
   print("Division by zero is error")
except SyntaxError as se:
   print("The syntax in your input has an error")
except:
   print("Wrong input")
else:
   print("No exceptions")
finally:
   print("This will work no matter what")

# Value error with loops
valid = False
while not valid:
   try:
    n = int(input("Enter a number:"))
    while n%2==0:
      print("bye")
    valid = True
   except ValueError as ve:
      print("invalid")
