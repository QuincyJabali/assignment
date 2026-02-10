gross_salary=int(input("Enter gross salary:"))
print(gross_salary)

if gross_salary>=0 and gross_salary<5999:
    print("150.00")
elif gross_salary >= 5999 and gross_salary<7999:
    print("300.00")    
elif gross_salary >= 7999 and gross_salary< 11999:
    print("400.00") 
elif gross_salary >=11999 and gross_salary< 14999:
    print("500.00")       
elif gross_salary >=14999 and gross_salary<19999:
    print("600.00")
elif gross_salary >=19999 and gross_salary<24999:
    print("750.00") 
elif gross_salary >=24999 and gross_salary<29999:
    print("850.00")
elif gross_salary >=29999 and gross_salary<49999:
    print("1000.00")
elif gross_salary >=49999 and gross_salary<99999:
    print("1500.00") 
elif gross_salary >=100000:
    print("2000.00")  
else:
    print("Invalid")                        