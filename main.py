import random
while True:
  a1=random.randint(1,100)
  a2=random.randint(1,100)
  print(a1 , " * " ,a2," =")
  user=int(input("Enter Answer : "))
  if a1*a2==user:
    print("Correct!")
  else:
    print("Try again!")
  print("1) Continue 2)Quit\n")
  selection=int(input("Enter Choice : "))
  if selection==2:
    break
