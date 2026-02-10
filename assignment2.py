year=int(input('Enter year: '))

if year%4 == 0 :
    print("Leap Year")
else:
    if year%100 == 0 :
        print("Not Leap Year")   
    elif year%400 == 0 :
        print("Leap Year")   
    else:
        print("Not Leap Year")    