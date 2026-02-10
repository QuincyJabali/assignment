marks= float(input("Enter student marks:"))
# print(marks)

if marks >=0 and marks < 30:
    print('Below average')
elif marks >=30 and marks<45:
    print('Average')    
elif marks>=45 and marks<75:
    print('Above average')    
elif marks>=75 and marks<= 100:
    print('Excelent')    
else:
    print('Invalid score')    