totalday=int(input("Enter total number of working days.  "))
present=int(input("Enter number of days you were present.  "))

percent=(present/totalday)*100

if percent>=75:
    print("You are eligible for the exam!")

else:
    print("You are not eligible for the exam.")