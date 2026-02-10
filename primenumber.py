for number in range(1,51) :
    # print(prime_numbers)
    is_prime=True
    for i in range (2,number):
        if number % i == 0 :
            is_prime=False 
            # break
    if is_prime :
        print(number)    

