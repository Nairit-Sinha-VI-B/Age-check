Age = int(input("Enter your age: "))

if Age < 5:
    print("You are a toddler.")
elif Age <= 13:
    print("You are a child.")
elif Age <= 19:
    print("You are a teenager.")
elif Age <= 64:
    print("You are an adult.")
elif Age < 65:
    print("You are a senior citizen.")
elif Age >= 65:
    print("Gosh, you are really old! Take care of yourself. Good luck with that.")
else:
    print("Bro's not even human, how are you still alive? Are you a vampire or something?")