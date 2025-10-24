try:
  age= int(input("Enter your age:"))
  if age>=18:
    print("you are eligible to vote.")
  else:
    print("you are not eligiblr to vote.")
    exept ValueError:
     print("please enter a valid integer for age.")
