
salary=int(input("Enter gross salary"))
print(salary)

if salary>=0 and salary<5999:
    print("150.00")
elif salary >= 5999 and salary<7999:
    print("300.00")    
elif salary >= 7999 and salary< 11999:
    print("400.00") 
elif salary >=11999 and salary< 14999:
    print("500.00")       
elif salary >=14999 and salary<19999:
    print("600.00")
elif salary >=19999 and salary<24999:
    print("750.00") 
elif salary >=24999 and salary<29999:
    print("850.00")
elif salary >=29999 and salary<49999:
    print("1000.00")
elif salary >=49999 and salary<99999:
    print("1500.00") 
elif salary >=100000:
    print("200.00")  
else:
    print("Invalid")                        